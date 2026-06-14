# main_routes.py
from flask import (
    Blueprint,
    render_template,
    request,
    flash,
    redirect,
    send_file
)
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import os
from app.utils.geo import (
    obter_coordenadas,
    calcular_distancia,
    gerar_mapa,
    salvar_mapa_como_imagem
)
from app.utils.estados import ESTADOS_BR

# Blueprint para rotas principais
main_bp = Blueprint(
    "main",
    __name__
)

# Rota principal
@main_bp.route("/", methods=["GET", "POST"])
def index():

    # Variáveis para armazenar dados do formulário e resultados
    origem = None
    destino = None
    oficial = None

    uf_origem = None
    uf_destino = None

    coord_origem = None
    coord_destino = None

    distancia = None
    mapa_html = None

    # Processar o formulário quando for submetido
    if request.method == "POST":

        origem = request.form.get("origem")
        destino = request.form.get("destino")
        oficial = request.form.get("oficial")

        uf_origem = request.form.get("uf_origem")
        uf_destino = request.form.get("uf_destino")

        origem_completa = f"{origem}, {uf_origem}, Brasil"
        destino_completo = f"{destino}, {uf_destino}, Brasil"

        coord_origem = obter_coordenadas(origem_completa)
        coord_destino = obter_coordenadas(destino_completo)

        # Verificar se as coordenadas foram obtidas corretamente
        if not coord_origem or not coord_destino:

            flash(
                "Não foi possível localizar uma das cidades informadas.",
                "danger"
            )

        else:

            distancia = calcular_distancia(
                coord_origem,
                coord_destino
            )

            mapa = gerar_mapa(
                coord_origem,
                coord_destino,
                origem,
                destino
            )

            mapa_html = mapa.get_root().render()

    # Renderizar a página com os dados e resultados
    return render_template(
        "index.html",
        origem=origem,
        destino=destino,
        oficial=oficial,
        uf_origem=uf_origem,
        uf_destino=uf_destino,
        coord_origem=coord_origem,
        coord_destino=coord_destino,
        distancia=distancia,
        estados=ESTADOS_BR,
        mapa_html=mapa_html
    )

# Rota para carregar o PDF
@main_bp.route("/loading_pdf", methods=["POST"])
def loading_pdf():

    # Obter os dados do formulário
    origem = request.form.get("origem")
    destino = request.form.get("destino")
    oficial = request.form.get("oficial")

    uf_origem = request.form.get("uf_origem")
    uf_destino = request.form.get("uf_destino")

    # Renderizar a página de carregamento do PDF com os dados
    return render_template(
        "loading_pdf.html",
        origem=origem,
        destino=destino,
        oficial=oficial,
        uf_origem=uf_origem,
        uf_destino=uf_destino
    )

# Rota para gerar o PDF
@main_bp.route("/gerar_pdf")
def gerar_pdf():

    # Obter os dados do formulário
    origem = request.args.get("origem")
    destino = request.args.get("destino")
    oficial = request.args.get("oficial")

    uf_origem = request.args.get("uf_origem")
    uf_destino = request.args.get("uf_destino")

    origem_completa = f"{origem}, {uf_origem}, Brasil"
    destino_completo = f"{destino}, {uf_destino}, Brasil"

    coord_origem = obter_coordenadas(origem_completa)
    coord_destino = obter_coordenadas(destino_completo)

    # Verificar se as coordenadas foram obtidas corretamente
    if not coord_origem or not coord_destino:

        flash(
            "Não foi possível gerar PDF.",
            "danger"
        )

        return redirect("/")

    # DISTÂNCIA
    distancia = calcular_distancia(
        coord_origem,
        coord_destino
    )

    # MAPA
    mapa = gerar_mapa(
        coord_origem,
        coord_destino,
        origem,
        destino
    )

    imagem_mapa = salvar_mapa_como_imagem(mapa)

    # BASE PROJETO
    BASE_DIR = os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            "..",
            ".."
        )
    )

    # PASTA PDF
    pasta_pdf = os.path.join(
        BASE_DIR,
        "app",
        "static",
        "maps"
    )

    os.makedirs(
        pasta_pdf,
        exist_ok=True
    )

    # ==================================================
    # NOME PDF
    # ==================================================

    nome_arquivo = f"Rota GIS - {oficial}.pdf"

    # ==================================================
    # CAMINHO PDF
    # ==================================================

    caminho_pdf = os.path.join(
        pasta_pdf,
        nome_arquivo
    )

    # PDF
    pdf = canvas.Canvas(
        caminho_pdf,
        pagesize=A4
    )

    pdf.setTitle(
        f"Rota GIS - {oficial}"
    )

    largura, altura = A4

    # ==================================================
    # CABEÇALHO
    # ==================================================

    pdf.setFillColorRGB(0.75, 0, 0)

    pdf.rect(
        0,
        altura - 90,
        largura,
        90,
        fill=1,
        stroke=0
    )

    pdf.setFillColorRGB(1, 1, 1)

    pdf.setFont(
        "Helvetica-Bold",
        28
    )

    pdf.drawCentredString(
        largura / 2,
        altura - 50,
        "Sistema Rotas GIS"
    )

    pdf.setFont(
        "Helvetica",
        12
    )

    pdf.drawCentredString(
        largura / 2,
        altura - 72,
        "Relatório Geográfico de Distância"
    )

    # ==================================================
    # CARD PRINCIPAL
    # ==================================================

    pdf.setFillColorRGB(0.96, 0.96, 0.96)

    pdf.roundRect(
        40,
        altura - 340,
        515,
        190,
        12,
        fill=1,
        stroke=0
    )

    # TÍTULO
    pdf.setFillColorRGB(0.2, 0.2, 0.2)

    pdf.setFont(
        "Helvetica-Bold",
        18
    )

    pdf.drawCentredString(
        largura / 2,
        altura - 190,
        f"Oficial de Justiça: {oficial}"
    )

    # LINHA
    pdf.setStrokeColorRGB(0.8, 0.8, 0.8)

    pdf.line(
        70,
        altura - 210,
        520,
        altura - 210
    )

    # ORIGEM
    pdf.setFont(
        "Helvetica-Bold",
        14
    )

    pdf.drawString(
        70,
        altura - 245,
        "Origem"
    )

    pdf.setFont(
        "Helvetica",
        13
    )

    pdf.drawString(
        70,
        altura - 265,
        f"{origem}/{uf_origem}"
    )

    # DESTINO
    pdf.setFont(
        "Helvetica-Bold",
        14
    )

    pdf.drawRightString(
        520,
        altura - 245,
        "Destino"
    )

    pdf.setFont(
        "Helvetica",
        13
    )

    pdf.drawRightString(
        520,
        altura - 265,
        f"{destino}/{uf_destino}"
    )

    # ==================================================
    # DISTÂNCIA
    # ==================================================

    pdf.setFillColorRGB(0.85, 0.85, 0.85)

    pdf.roundRect(
        170,
        altura - 320,
        250,
        55,
        15,
        fill=1,
        stroke=0
    )

    pdf.setFillColorRGB(0.1, 0.1, 0.1)

    pdf.setFont(
        "Helvetica-Bold",
        30
    )

    pdf.drawCentredString(
        largura / 2,
        altura - 300,
        f"{distancia} KM"
    )

    # ==================================================
    # TÍTULO MAPA
    # ==================================================

    pdf.setFillColorRGB(0.2, 0.2, 0.2)

    pdf.setFont(
        "Helvetica-Bold",
        16
    )

    pdf.drawString(
        50,
        altura - 390,
        "Mapa Geográfico"
    )

    # ==================================================
    # BORDA MAPA
    # ==================================================

    pdf.setFillColorRGB(0.94, 0.94, 0.94)

    pdf.roundRect(
        40,
        90,
        515,
        340,
        12,
        fill=1,
        stroke=0
    )

    # MAPA
    pdf.drawImage(
        imagem_mapa,
        52,
        102,
        width=490,
        height=315
    )

    # ==================================================
    # RODAPÉ
    # ==================================================

    pdf.setStrokeColorRGB(0.8, 0.8, 0.8)

    pdf.line(
        40,
        65,
        555,
        65
    )

    pdf.setFillColorRGB(0.45, 0.45, 0.45)

    pdf.setFont(
        "Helvetica",
        10
    )

    pdf.drawCentredString(
        largura / 2,
        45,
        "Documento gerado automaticamente pelo Sistema Rotas GIS"
    )

    # ==================================================
    # SALVAR PDF
    # ==================================================

    pdf.save()

    # ==================================================
    # RETORNAR PDF
    # ==================================================

    return send_file(
        caminho_pdf,
        mimetype="application/pdf",
        as_attachment=False
    )