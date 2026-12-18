"""Anonymous public HTTP and browser smoke tests. No passwords, patient data or bypass tokens."""
import concurrent.futures
import os
import time
import unittest
import urllib.request
from playwright.sync_api import sync_playwright, expect

VERCEL = {
    "Portfolio": "https://habib-projects-portfolio.vercel.app",
    "DICOM": "https://dicom-ten.vercel.app",
    "DocAssist": "https://habib-docassist-lab.vercel.app",
    "MOVIX": "https://habib-movix-lab.vercel.app",
    "SafeWatch": "https://safewatch-kcma.vercel.app",
    "ConnectCare": "https://ai-chatbot-frontend-bay.vercel.app",
}
RENDER = {
    "CardioSignal": "https://habib-cardiosignal-lab.onrender.com/_stcore/health",
    "Hospital IoT": "https://habib-hospital-iot-lab.onrender.com/_stcore/health",
    "BioRobotics": "https://habib-biorobotics-lab.onrender.com/_stcore/health",
    "MedPredict": "https://habib-medpredict-lab.onrender.com/_stcore/health",
    "MedSec": "https://habib-medsec-lab.onrender.com/_stcore/health",
    "E-Nose": "https://enose-pro-web.onrender.com/",
    "UniFix": "https://unifix-istmt-web.onrender.com/",
}

def check_http(item):
    name, url = item
    last = None
    for attempt in range(2):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent":"Portfolio smoke test/1.0"}), timeout=100) as response:
                if response.status != 200:
                    raise RuntimeError(f"HTTP {response.status}")
                if not response.geturl().startswith(url.split("/")[0]+"//"+url.split("/")[2]+"/") and response.geturl().rstrip("/") != url.rstrip("/"):
                    raise RuntimeError("Unexpected origin redirect")
                body = response.read(65536)
                if not body:
                    raise RuntimeError("Empty response")
                if "_stcore/health" in url and body.strip().lower() != b"ok":
                    raise RuntimeError("Unexpected Streamlit health response")
                return name, None
        except Exception as exc:
            last = str(exc)
            if attempt == 0:
                time.sleep(5)
    return name, last

class PublicHTTP(unittest.TestCase):
    def test_cloud_endpoints(self):
        targets = RENDER if os.environ.get("CHECK_RENDER") == "1" else VERCEL
        with concurrent.futures.ThreadPoolExecutor(max_workers=7) as pool:
            results = list(pool.map(check_http, targets.items()))
        for name, error in results:
            with self.subTest(app=name):
                self.assertIsNone(error, error)
                print(f"{name}: anonymous HTTP 200")

class BrowserLab(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pw = sync_playwright().start()
        cls.browser = cls.pw.chromium.launch()
    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.pw.stop()
    def setUp(self):
        self.context = self.browser.new_context(viewport={"width":390,"height":844},accept_downloads=True)
        self.page = self.context.new_page()
        self.errors = []
        self.page.on("pageerror", lambda e: self.errors.append(str(e)))
    def tearDown(self):
        self.context.close()
    def visit(self,url):
        response = self.page.goto(url,wait_until="domcontentloaded",timeout=45000)
        self.assertIsNotNone(response)
        self.assertEqual(response.status,200)
        self.assertEqual(self.page.url.split("/")[2],url.split("/")[2])
    def assert_clean(self):
        self.assertEqual(self.errors,[])
    def test_portfolio(self):
        self.visit(VERCEL["Portfolio"])
        expect(self.page.locator("h1")).to_contain_text("Habib Lahmar")
        expect(self.page.locator("#projects .project")).to_have_count(15)
        expect(self.page.locator('a[href="https://habib-docassist-lab.vercel.app"]')).to_be_visible()
        self.assertTrue(self.page.evaluate("document.documentElement.scrollWidth <= innerWidth+1"))
        self.assert_clean()
    def test_docassist(self):
        self.visit(VERCEL["DocAssist"])
        self.page.locator("#query").fill("How many remote work days?")
        self.page.get_by_role("button",name="Retrieve",exact=True).click()
        expect(self.page.locator("#results .result").first).to_contain_text("3 days")
        self.page.locator("#query").fill("MRI safety protocol?")
        self.page.get_by_role("button",name="Retrieve",exact=True).click()
        expect(self.page.locator("#results")).to_contain_text("No supported passage found")
        self.assert_clean()
    def test_scanner(self):
        self.visit(VERCEL["DICOM"]+"/scanner.html")
        expect(self.page.locator("canvas")).to_be_visible()
        previous=self.page.locator("#metrics").inner_text()
        self.page.locator("#width").evaluate("(e)=>{e.value=2000;e.dispatchEvent(new Event('input',{bubbles:true}));}")
        self.assertNotEqual(previous,self.page.locator("#metrics").inner_text())
        self.page.locator("#reset").click()
        expect(self.page.locator("#width")).to_have_value("160")
        with self.page.expect_download() as dl:
            self.page.locator("#export").click()
        self.assertEqual(dl.value.suggested_filename,"scanner.csv")
        self.assert_clean()
    def test_threshold(self):
        self.visit(VERCEL["DICOM"]+"/seuil.html")
        expect(self.page.locator("#chart table")).to_be_visible()
        previous=self.page.locator("#metrics").inner_text()
        self.page.locator("#setting").evaluate("(e)=>{e.value=85;e.dispatchEvent(new Event('input',{bubbles:true}));}")
        self.assertNotEqual(previous,self.page.locator("#metrics").inner_text())
        self.page.locator("#reset").click()
        expect(self.page.locator("#setting")).to_have_value("43")
        self.assert_clean()
    def test_connectcare_demo(self):
        self.visit(VERCEL["ConnectCare"]+"/?demo")
        self.page.get_by_role("button",name="Ouvrir le chat").click()
        self.page.get_by_role("button",name="Vocabulaire").click()
        expect(self.page.get_by_text("Exemple fictif · ECG signifie",exact=False)).to_be_visible()
        expect(self.page.get_by_role("textbox",name="Message fictif")).to_be_enabled()
        self.page.get_by_role("textbox",name="Message fictif").fill("Exemple fictif")
        self.page.get_by_role("button",name="Envoyer").click()
        expect(self.page.get_by_text("Démo locale · Message reçu.",exact=False)).to_be_visible()
        self.assert_clean()
    def test_signal_loss_demo(self):
        self.visit(VERCEL["Portfolio"]+"/labs/mouvement.html")
        before=self.page.locator("#metrics").inner_text()
        self.page.locator("#setting").evaluate("(e)=>{e.value=0;e.dispatchEvent(new Event('input',{bubbles:true}));}")
        self.assertNotEqual(before,self.page.locator("#metrics").inner_text())
        self.page.locator("#reset").click()
        expect(self.page.locator("#setting")).to_have_value("300")
        with self.page.expect_download() as dl:
            self.page.locator("#export").click()
        self.assertEqual(dl.value.suggested_filename,"mouvement.csv")
        self.assert_clean()
    def test_enose_error_demo(self):
        self.visit(VERCEL["Portfolio"]+"/labs/capteurs.html")
        before=self.page.locator("#metrics").inner_text()
        self.page.locator("#setting").select_option("0")
        self.assertNotEqual(before,self.page.locator("#metrics").inner_text())
        self.page.locator("#reset").click()
        expect(self.page.locator("#setting")).to_have_value("2")
        with self.page.expect_download() as dl:
            self.page.locator("#export").click()
        self.assertEqual(dl.value.suggested_filename,"capteurs.csv")
        self.assert_clean()
    def test_movix_full_workflow(self):
        self.visit(VERCEL["MOVIX"])
        form=self.page.locator("form.qc-form")
        def complete(dose):
            expect(form.get_by_role("heading",name="Test Configuration")).to_be_visible()
            form.get_by_role("button",name="Next",exact=True).click()
            expect(form.get_by_role("heading",name="Measurement Results")).to_be_visible()
            form.locator(".form-group").filter(has_text="Radiation Dose (mGy)").locator("input").fill(dose)
            form.get_by_role("button",name="Next",exact=True).click()
            expect(form.get_by_role("heading",name="Test Review")).to_be_visible()
            form.get_by_role("button",name="Submit Test").click()
        complete("0.070")
        expect(self.page.get_by_role("heading",name="Daily QC · PASS")).to_be_visible()
        expect(self.page.locator("tbody tr")).to_have_count(3)
        self.page.locator("nav").get_by_role("button",name="Report",exact=True).click()
        expect(self.page.get_by_role("button",name="Print or save PDF")).to_be_visible()
        self.page.locator("nav").get_by_role("button",name="New Test",exact=True).click()
        complete("0.090")
        expect(self.page.get_by_role("heading",name="Daily QC · FAIL")).to_be_visible()
        self.page.reload(wait_until="domcontentloaded")
        self.page.locator("nav").get_by_role("button",name="History",exact=True).click()
        expect(self.page.get_by_role("heading",name="Local history")).to_be_visible()
        expect(self.page.locator("main section").get_by_role("button")).to_have_count(2)
        self.assert_clean()

    def test_react_mounts(self):
        for name in ["MOVIX","SafeWatch","ConnectCare"]:
            with self.subTest(app=name):
                self.errors.clear()
                self.visit(VERCEL[name])
                self.page.wait_for_function("document.querySelector('#root')?.innerText.trim().length > 0",timeout=30000)
                self.assert_clean()

if __name__ == "__main__":
    unittest.main(verbosity=2)
