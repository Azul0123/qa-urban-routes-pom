import helpers
import data
from selenium import webdriver
from pages import UrbanRoutesPage

class TestUrbanRoutes:


        @classmethod
        def setup_class(cls):
            # no modificar
            from selenium.webdriver import DesiredCapabilities
            capabilities = DesiredCapabilities.CHROME
            capabilities["goog:loggingPrefs"] = {'performance': 'ALL'}
            cls.driver = webdriver.Chrome()
            cls.driver.implicitly_wait(5)
            cls.urban_routes_page = UrbanRoutesPage(cls.driver)
            # Revisa que la URL no ha expirado
            if helpers.is_url_reachable(data.URBAN_ROUTES_URL):
                print("Connected to the Urban Routes server")
            else:
                print("Cannot connect to Urban Routes. Check the server is on and still running")

        @classmethod
        def teardown_class(cls):
            cls.driver.quit()
        def test_set_route(self):
                # Agregar en S9
                pass

            # Prueba para seleccionar el plan de transporte
        def test_select_plan(self):
                # Agregar en S9
                pass

            # Prueba para ingresar el número telefónico
        def test_fill_phone_number(self):
                # Agregar en S9
                pass

            # Prueba para agregar una tarjeta
        def test_fill_card(self):
                # Agregar en S9
                pass

            # Prueba para agregar un comentario al conductor
        def test_comment_for_driver(self):
                # Agregar en S9
                pass

            # Prueba para pedir una manta y pañuelos
        def test_order_blanket_and_handkerchiefs(self):
                # Agregar en S9
                pass

            # Prueba para pedir dos helados
        def test_order_2_ice_creams(self):
                for i in range(2):
                    # Agregar en S9
                    pass

            # Prueba para comprobar que aparece el modelo del vehículo
        def test_car_search_model_appears(self):
                # Agregar en S9
                pass
