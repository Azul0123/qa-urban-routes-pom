import helpers
import data
from selenium import webdriver
from pages import UrbanRoutesPage

class TestUrbanRoutes:


        @classmethod
        def setup_class(cls):

                # Configurar Chrome para registrar eventos de rendimiento
                options = webdriver.ChromeOptions()
                options.set_capability("goog:loggingPrefs", {"performance": "ALL"})

                # Iniciar navegador
                cls.driver = webdriver.Chrome(options=options)
                cls.driver.implicitly_wait(5)

                # Inicializar Page Object
                cls.urban_routes_page = UrbanRoutesPage(cls.driver)

                # Revisar que la URL no haya expirado
                if helpers.is_url_reachable(data.URBAN_ROUTES_URL):
                    print("Connected to the Urban Routes server")
                else:
                    cls.driver.quit()
                    raise Exception(
                        "Cannot connect to Urban Routes. "
                        "Check that the server is on and still running."
                    )
        @classmethod
        def teardown_class(cls):
            cls.driver.quit()
        def test_set_route(self):
            self.driver.get(data.URBAN_ROUTES_URL)

            page = self.urban_routes_page

            page.set_from(data.ADDRESS_FROM)
            page.set_to(data.ADDRESS_TO)

            assert page.get_from() == data.ADDRESS_FROM
            assert page.get_to() == data.ADDRESS_TO

            # Prueba para seleccionar el plan de transporte
        def test_select_plan(self):
            page = self.urban_routes_page

            page.click_taxi_button()
            page.select_comfort()

            assert page.get_selected_tariff() == "Comfort"
            # Prueba para ingresar el número telefónico
        def test_fill_phone_number(self):
            page = self.urban_routes_page

            page.click_phone_number_button()
            page.set_phone_number(data.PHONE_NUMBER)
            page.click_phone_next_button()

            code = helpers.retrieve_phone_code(self.driver)

            page.set_sms_code(code)
            page.click_phone_confirm_button()

            assert page.get_saved_phone_number() == data.PHONE_NUMBER

            # Prueba para agregar una tarjeta
        def test_fill_card(self):
            page = self.urban_routes_page

            page.click_payment_method_button()
            page.click_add_card_button()

            page.set_card_number(data.CARD_NUMBER)
            page.set_card_code(data.CARD_CODE)

            page.confirm_add_card()
            page.close_card_modal()

            assert page.get_saved_payment_method() != ""

            # Prueba para agregar un comentario al conductor
        def test_comment_for_driver(self):
            page = self.urban_routes_page

            page.set_comment(data.MESSAGE_FOR_DRIVER)

            assert self.driver.find_element(
                *page.comment_field
            ).get_attribute("value") == data.MESSAGE_FOR_DRIVER

            # Prueba para pedir una manta y pañuelos
        def test_order_blanket_and_handkerchiefs(self):
            page = self.urban_routes_page

            page.click_blanket_switch()

            assert page.get_blanket_status() is True

            # Prueba para pedir dos helados
        def test_order_2_ice_creams(self):
                page = self.urban_routes_page

                page.add_two_ice_creams()

                assert page.get_ice_cream_quantity() == "2"

            # Prueba para comprobar que aparece el modelo del vehículo
        def test_car_search_model_appears(self):
            page = self.urban_routes_page

            page.select_comfort()
            page.set_comment(data.MESSAGE_FOR_DRIVER)
            page.click_order_taxi()

            assert page.is_car_search_modal_displayed() is True
