import csv
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

class Parsing:
    def __init__(self, url):
        self._url = url
        service = Service(executable_path="/usr/bin/chromedriver")

        self.driver = webdriver.Chrome(service=service)
        with open("products.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Название", "Цена", "Ссылка"])

    def pars_product(self):
        for i in range(1, 36):
            self.driver.get(f"https://1k.by/gift/accessories-wristwatch/page{i}")
            time.sleep(2)

            main_products = self.driver.find_elements(By.XPATH, '/html/body/div[1]/main/div[3]/div[1]/div[3]')
            toggle_products = self.driver.find_elements(By.XPATH, '/html/body/div[1]/main/div[3]/div[1]/div[5]')
            all_products = main_products + toggle_products

            for product in all_products:
                try:
                    name_el = product.find_element(By.CLASS_NAME, 'prod__link')
                    price_el = product.find_element(By.CLASS_NAME, 'money__val')
                    name = name_el.text
                    price = price_el.text
                    link = name_el.get_attribute('href')
                    with open("products.csv", "a", newline="", encoding="utf-8") as file:
                        writer = csv.writer(file)
                        writer.writerow([name, price, link])
                except Exception as e:
                    print(f"Ошибка парсинга товара: {e}")

        self.driver.quit()


def main():
    pars = Parsing("https://1k.by/gift/accessories-wristwatch/")
    pars.pars_product()
if __name__ == '__main__':
    main()