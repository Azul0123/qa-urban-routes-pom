
from selenium.webdriver.common.by import By


class UrbanRoutesPage:

    # Campos de origen y destino
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')

    # Selección de tarifa y solicitud de taxi
    comfort_tariff = (By.XPATH, '//div[contains(text(), "Comfort")]')
    taxi_button = (By.XPATH, '//button[contains(text(), "Pedir un taxi")]')
    selected_tariff = (By.XPATH, '//div[@class="tcard active"]//div[@class="tcard-title"]')

    # Número de teléfono
    phone_number_button = (By.XPATH, '//div[@class="np-button"]//div[contains(text(), "Número de teléfono")]')
    phone_field = (By.ID, 'phone')
    phone_next_button = (By.CSS_SELECTOR, '.full')
    sms_code_field = (By.ID, 'code')
    phone_confirm_button = (By.XPATH, '//button[contains(text(), "Confirmar")]')
    saved_phone_number = (By.CLASS_NAME, 'np-text')

    # Método de pago y tarjeta
    payment_method_button = (By.XPATH, '//div[@class="pp-button filled"]//div[contains(text(), "Método de pago")]')
    add_card_button = (By.XPATH, '//div[contains(text(), "Agregar tarjeta")]')
    card_number_field = (By.ID, 'number')
    card_code_field = (By.XPATH, '//input[@class="card-input" and @id="code"]')
    confirm_add_card_button = (By.XPATH, '//button[contains(text(), "Agregar")]')
    close_card_modal_button = (By.XPATH, '//div[@class="payment-picker open"]//button[@class="close-button section-close"]')
    saved_payment_method = (By.CLASS_NAME, 'pp-value-text')

    # Comentarios para el conductor
    comment_field = (By.ID, 'comment')

    # Manta y pañuelos
    blanket_switch = (By.CLASS_NAME, 'switch')
    blanket_switch_status = (By.CLASS_NAME, 'switch-input')

    # Helados
    ice_cream_plus_button = (By.CLASS_NAME, 'counter-plus')
    ice_cream_quantity = (By.CLASS_NAME, 'counter-value')

    # Solicitud y búsqueda del automóvil
    order_taxi_button = (By.CLASS_NAME, 'smart-button-wrapper')
    car_search_modal = (By.CLASS_NAME, 'order-body')

    def __init__(self, driver):
        self.driver = driver

    # Ingresar origen y destino
    def set_from(self, address):
        self.driver.find_element(*self.from_field).send_keys(address)

    def set_to(self, address):
        self.driver.find_element(*self.to_field).send_keys(address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_attribute("value")

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_attribute("value")

    # Seleccionar tarifa Comfort
    def select_comfort(self):
        self.driver.find_element(*self.comfort_tariff).click()

    def get_selected_tariff(self):
        return self.driver.find_element(*self.selected_tariff).text

    # Solicitar taxi
    def click_taxi_button(self):
        self.driver.find_element(*self.taxi_button).click()

    # Número de teléfono
    def click_phone_number_button(self):
        self.driver.find_element(*self.phone_number_button).click()

    def set_phone_number(self, phone):
        self.driver.find_element(*self.phone_field).send_keys(phone)

    def click_phone_next_button(self):
        self.driver.find_element(*self.phone_next_button).click()

    def set_sms_code(self, code):
        self.driver.find_element(*self.sms_code_field).send_keys(code)

    def click_phone_confirm_button(self):
        self.driver.find_element(*self.phone_confirm_button).click()

    def get_saved_phone_number(self):
        return self.driver.find_element(*self.saved_phone_number).text

    # Método de pago
    def click_payment_method_button(self):
        self.driver.find_element(*self.payment_method_button).click()

    def click_add_card_button(self):
        self.driver.find_element(*self.add_card_button).click()

    def set_card_number(self, card_number):
        self.driver.find_element(*self.card_number_field).send_keys(card_number)

    def set_card_code(self, card_code):
        self.driver.find_element(*self.card_code_field).send_keys(card_code)

    def confirm_add_card(self):
        self.driver.find_element(*self.confirm_add_card_button).click()

    def close_card_modal(self):
        self.driver.find_element(*self.close_card_modal_button).click()

    def get_saved_payment_method(self):
        return self.driver.find_element(*self.saved_payment_method).text

    # Comentario para el conductor
    def set_comment(self, comment):
        self.driver.find_element(*self.comment_field).send_keys(comment)

    # Manta y pañuelos
    def click_blanket_switch(self):
        self.driver.find_element(*self.blanket_switch).click()

    def get_blanket_status(self):
        return self.driver.find_element(*self.blanket_switch_status).is_selected()

    # Agregar dos helados
    def add_two_ice_creams(self):
        for i in range(2):
            self.driver.find_element(*self.ice_cream_plus_button).click()

    def get_ice_cream_quantity(self):
        return self.driver.find_element(*self.ice_cream_quantity).text

    # Ordenar taxi y comprobar búsqueda del automóvil
    def click_order_taxi(self):
        self.driver.find_element(*self.order_taxi_button).click()

    def is_car_search_modal_displayed(self):
        return self.driver.find_element(*self.car_search_modal).is_displayed()
