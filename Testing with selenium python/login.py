import unittest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

class TestVerifyFunctionalLogin(unittest.TestCase):

    def setUp(self):
        self.browser = webdriver.Chrome(ChromeDriverManager().install())
        
    def test_success_login_with_email_and_password_registered(self):
        self.browser.get("https://barru.pythonanywhere.com")
        time.sleep(3)
        self.browser.find_element(By.CSS_SELECTOR, "input#email").send_keys("batch18@gmail.com")
        time.sleep(1)
        self.browser.find_element(By.ID, "password").send_keys("batch18")
        time.sleep(1)
        self.browser.find_element(By.XPATH, "/html/body/div/div[2]/form/input[3]").click()
        time.sleep(6)
        
        txt_popup_atas = self.browser.find_element(By.ID, "swal2-title").text
        txt_popup_bawah = self.browser.find_element(By.ID, "swal2-content").text
        time.sleep(2)
        
        self.assertIn("Welcome", txt_popup_atas)
        self.assertEqual(txt_popup_bawah,"Anda Berhasil Login")
        
    def test_failed_login_with_email_and_password_not_registered(self):
        self.browser.get("https://barru.pythonanywhere.com")
        time.sleep(3)
        self.browser.find_element(By.CSS_SELECTOR, "input#email").send_keys("barrutampan@yahoo.com")
        time.sleep(1)
        self.browser.find_element(By.ID, "password").send_keys("barrutampan")
        time.sleep(1)
        self.browser.find_element(By.XPATH, "/html/body/div/div[2]/form/input[3]").click()
        time.sleep(6)
        
        txt_popup_atas = self.browser.find_element(By.ID, "swal2-title").text
        txt_popup_bawah = self.browser.find_element(By.ID, "swal2-content").text
        time.sleep(2)
        
        self.assertEqual(txt_popup_atas,"User's not found")
        self.assertEqual(txt_popup_bawah,"Email atau Password Anda Salah")

    def test_login_gagal_dengan_email_kosong_dan_password_kosong(self):
        self.browser.get("https://barru.pythonanywhere.com")
        time.sleep(3)
        self.browser.find_element(By.XPATH, "/html/body/div/div[2]/form/input[3]").click()
        time.sleep(6)

        txt_popup_atas = self.browser.find_element(By.ID, "swal2-title").text
        txt_popup_bawah = self.browser.find_element(By.ID, "swal2-content").text
        time.sleep(2)
        
        self.assertEqual(txt_popup_atas,"Cek Formulir Anda")
        self.assertEqual(txt_popup_bawah,"Email & Password tidak boleh kosong")

    def test_login_gagal_dengan_mengosongkan_email_dan_menginput_password_valid(self):
        self.browser.get("https://barru.pythonanywhere.com")
        time.sleep(3)
        self.browser.find_element(By.ID, "password").send_keys("aku123")
        time.sleep(1)
        self.browser.find_element(By.XPATH, "/html/body/div/div[2]/form/input[3]").click()
        time.sleep(6)
        
        txt_popup_atas = self.browser.find_element(By.ID, "swal2-title").text
        txt_popup_bawah = self.browser.find_element(By.ID, "swal2-content").text
        time.sleep(2)
        
        self.assertEqual(txt_popup_atas,"Cek Formulir Anda")
        self.assertEqual(txt_popup_bawah,"Email tidak boleh kosong")

    def test_login_gagal_dengan_menginput_email_valid_dan_mengosongkan_password(self):
        self.browser.get("https://barru.pythonanywhere.com")
        time.sleep(3)
        self.browser.find_element(By.CSS_SELECTOR, "input#email").send_keys("aku123@gmail.com")
        time.sleep(1)
        self.browser.find_element(By.XPATH, "/html/body/div/div[2]/form/input[3]").click()
        time.sleep(6)
        
        txt_popup_atas = self.browser.find_element(By.ID, "swal2-title").text
        txt_popup_bawah = self.browser.find_element(By.ID, "swal2-content").text
        time.sleep(2)
        
        self.assertEqual(txt_popup_atas,"Cek Formulir Anda")
        self.assertEqual(txt_popup_bawah,"Password tidak boleh kosong")
        
    def tearDown(self):
        self.browser.close()
    
if __name__ == '__main__':
    unittest.main()