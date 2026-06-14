from geopy.geocoders import Nominatim
from geopy.distance import geodesic

import folium
import os
import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


geolocator = Nominatim(
    user_agent="sistema_rotas_gis"
)


def obter_coordenadas(local):

    location = geolocator.geocode(local)

    if location:

        return (
            location.latitude,
            location.longitude
        )

    return None


def calcular_distancia(coord_origem, coord_destino):

    distancia = geodesic(
        coord_origem,
        coord_destino
    ).km

    return round(distancia, 2)


def gerar_mapa(
    coord_origem,
    coord_destino,
    origem,
    destino
):

    mapa = folium.Map(
    width="100%",
    height=745
)

    folium.Marker(
        coord_origem,
        tooltip=f"Origem: {origem}",
        icon=folium.Icon(color="green")
    ).add_to(mapa)

    folium.Marker(
        coord_destino,
        tooltip=f"Destino: {destino}",
        icon=folium.Icon(color="red")
    ).add_to(mapa)

    linha = folium.PolyLine(
        [coord_origem, coord_destino],
        weight=4
    )

    linha.add_to(mapa)

    mapa.fit_bounds([
        coord_origem,
        coord_destino
    ])

    return mapa

def salvar_mapa_como_imagem(mapa):

    # BASE DO PROJETO
    BASE_DIR = os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".."
        )
    )

    # PASTA MAPS
    pasta_maps = os.path.join(
        BASE_DIR,
        "static",
        "maps"
    )

    os.makedirs(
        pasta_maps,
        exist_ok=True
    )

    # CAMINHOS
    caminho_html = os.path.join(
        pasta_maps,
        "mapa.html"
    )

    caminho_png = os.path.join(
        pasta_maps,
        "mapa.png"
    )

    # SALVA HTML
    mapa.save(caminho_html)

    # CONFIG CHROME
    options = webdriver.ChromeOptions()

    options.add_argument("--headless")
    options.add_argument("--window-size=1400,900")

    driver = webdriver.Chrome(
        service=Service(
            ChromeDriverManager().install()
        ),
        options=options
    )

    # ABRE MAPA
    driver.get(
        f"file:///{caminho_html.replace(os.sep, '/')}"
    )

    # ESPERA RENDERIZAR
    time.sleep(3)

    # SCREENSHOT
    driver.save_screenshot(caminho_png)

    driver.quit()

    # ESPERA FINAL ESCRITA DISCO
    time.sleep(1)

    # RETORNA CAMINHO ABSOLUTO
    return os.path.abspath(caminho_png)