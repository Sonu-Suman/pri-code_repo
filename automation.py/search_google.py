from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager

chrome = webdriver.ChromeOptions()
browser = webdriver.Chrome(ChromeDriverManager().install())


search_string = "Sri+Krisna"

browser.get("https://www.google.com/search?q=" + search_string + "&Start" + str(0))
