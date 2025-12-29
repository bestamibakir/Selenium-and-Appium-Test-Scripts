import time
import random
import os
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy


options = UiAutomator2Options()
options.platform_name = "Android"
options.automation_name = "UiAutomator2"
options.device_name = "emulator-5554"
options.udid = "emulator-5554"

# Google Play Store
options.app_package = "com.android.vending"
options.app_activity = ".AssetBrowserActivity"
options.ensure_webviews_have_pages = True

# appium'a bağlanma
driver = webdriver.Remote("http://127.0.0.1:4723", options=options)

wait = WebDriverWait(driver, 30)

try:
    # navbardaki arama butonuna tıklama
    search_icon = f'new UiSelector().className("android.widget.ImageView").instance(3)'
    search_btn = wait.until(EC.visibility_of_element_located((AppiumBy.ANDROID_UIAUTOMATOR, search_icon)))
    search_btn.click()
    print("navbardaki search'e tıklandı")

    # asıl searchbox - yemeksepeti
    search_box_xpath = '//android.widget.TextView[@text="Search apps & games"]'
    search_input = wait.until(EC.element_to_be_clickable((AppiumBy.XPATH, search_box_xpath)))
    search_input.click()
    print("search box'a tıklandı")

    # searchbox'a yazmak için widget'ın EditText olması lazım
    search_box = wait.until(EC.visibility_of_element_located((AppiumBy.CLASS_NAME, "android.widget.EditText")))
    search_box.click()
    search_box.send_keys("yemeksepeti")
    print("yemeksepeti yazıldı")

    # enter'a bas
    driver.press_keycode(66)
    print("enter'a basıldı")

    # yemeksepeti uygulama sayfasına gitme
    ys_xpath = 'new UiSelector().descriptionContains("Food & Grocery")'
    yemeksepeti = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, ys_xpath)))
    yemeksepeti.click()
    print("uygulama sayfasına gidiliyo")

    # indirme işlemi
    install_btn = '//android.view.View[@content-desc="Install"]/parent::*/android.widget.Button'
    install_ys = wait.until(EC.visibility_of_element_located((AppiumBy.XPATH, install_btn)))
    install_ys.click()
    print("indirme butonuna tıklandı ve indirme başladı")

    # indirmeyi bekleme ve uygulamayı açma
    open_xpath = '//android.view.View[@content-desc="Open"]/parent::*/android.widget.Button'
    wait_download = WebDriverWait(driver, 120)
    print("indirme bekleniyo")
    open_ys = wait_download.until(EC.element_to_be_clickable((AppiumBy.XPATH, open_xpath)))
    time.sleep(1)
    open_ys.click()
    print("indirme tamamlandı ve uygulama açılıyo")

    # uygulamada devam et butonu
    continue_btn = wait.until(EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "Continue")))
    continue_btn.click()
    print("devam et")

    # konum izni
    #tam_konum = wait.until(EC.element_to_be_clickable((AppiumBy.ID, "com.android.permissioncontroller:id/permission_location_accuracy_radio_fine")))
    #tam_konum.click()
    yalnizca_kullanirken = wait.until(EC.element_to_be_clickable((AppiumBy.ID, "com.android.permissioncontroller:id/permission_allow_foreground_only_button")))
    yalnizca_kullanirken.click()
    print("konum izni verildi")

    # konum yazma
    konum_yaz = wait.until(EC.visibility_of_element_located((AppiumBy.ID, "com.inovel.app.yemeksepeti:id/searchEditText")))
    konum_yaz.click()
    konum_yaz.send_keys("istanbul")
    print("konum istanbul yazıldı")

    # konum seçme
    konumu_sec = wait.until(EC.visibility_of_element_located((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("İstanbul, Türkiye")')))
    konumu_sec.click()
    print("konum seçildi")

    # konum onayla
    konumu_onayla = wait.until(EC.visibility_of_element_located((AppiumBy.ID, "com.inovel.app.yemeksepeti:id/doneButton")))
    konumu_onayla.click()
    print("konum onaylandı")

    more_options = wait.until(EC.visibility_of_element_located((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Daha fazla yöntem görüntüle")')))
    more_options.click()
    print("daha fazla yöntem görüntülendi")

    email_yontemi = wait.until(EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "E-posta")))
    email_yontemi.click()
    print("email yöntemi seçildi")

    # email girme alanı
    email_gir = wait.until(EC.visibility_of_element_located((AppiumBy.ID, "com.inovel.app.yemeksepeti:id/inputFieldEditText")))
    email_gir.click()
    email_gir.send_keys(os.getenv("YS_EMAIL"))
    devam_et = wait.until(EC.visibility_of_element_located((AppiumBy.ID, "com.inovel.app.yemeksepeti:id/continueButton")))
    devam_et.click()
    sifre_xpath = f'//android.widget.EditText'
    sifre_gir = wait.until(EC.visibility_of_element_located((AppiumBy.XPATH, sifre_xpath)))
    sifre_gir.click()
    sifre_gir.send_keys(os.getenv("YS_PASSWORD"))

    sifreyle_giris_yap = wait.until(EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "Şifre ile giriş yap")))
    sifreyle_giris_yap.click()


except Exception as e:
    print(e)