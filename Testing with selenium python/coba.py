from selenium import webdriver

driver = webdriver.Chrome()
driver.get("http://selenium.dev")

# Menambahkan input untuk menjeda program
input()

# Menutup browser setelah input Enter ditekan
driver.quit()