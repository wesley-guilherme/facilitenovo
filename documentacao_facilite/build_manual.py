from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION_START
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "documentacao_facilite"
CAPTURAS = OUT_DIR / "capturas"
OUTPUT = OUT_DIR / "Manual_do_Usuario_Facilite.docx"
LOGO = ROOT / "assets" / "logo_facilite.png"

BLUE = "2463EB"          # named override: Facilite brand blue
NAVY = "172B4D"          # named override: Facilite navy
TEXT = "263238"
MUTED = "65727E"
LIGHT = "F4F7FC"         # named override: Facilite light surface
PALE_BLUE = "EAF0FF"     # named override: Facilite instructional callout
BORDER = "D8E1F0"
WHITE = "FFFFFF"
RED = "A62A2A"


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_cell_margins(cell, top=90, start=120, bottom=90, end=120):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for margin, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{margin}"))
        if node is None:
            node = OxmlElement(f"w:{margin}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def set_table_geometry(table, widths_dxa, indent_dxa=120):
    total = sum(widths_dxa)
    table.autofit = False
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    tbl_pr = table._tbl.tblPr
    tbl_w = tbl_pr.first_child_found_in("w:tblW")
    if tbl_w is None:
        tbl_w = OxmlElement("w:tblW")
        tbl_pr.append(tbl_w)
    tbl_w.set(qn("w:w"), str(total))
    tbl_w.set(qn("w:type"), "dxa")
    tbl_ind = tbl_pr.first_child_found_in("w:tblInd")
    if tbl_ind is None:
        tbl_ind = OxmlElement("w:tblInd")
        tbl_pr.append(tbl_ind)
    tbl_ind.set(qn("w:w"), str(indent_dxa))
    tbl_ind.set(qn("w:type"), "dxa")

    grid = table._tbl.tblGrid
    for child in list(grid):
        grid.remove(child)
    for width in widths_dxa:
        col = OxmlElement("w:gridCol")
        col.set(qn("w:w"), str(width))
        grid.append(col)

    for row in table.rows:
        for idx, cell in enumerate(row.cells):
            width = widths_dxa[idx]
            cell.width = Inches(width / 1440)
            tc_pr = cell._tc.get_or_add_tcPr()
            tc_w = tc_pr.first_child_found_in("w:tcW")
            if tc_w is None:
                tc_w = OxmlElement("w:tcW")
                tc_pr.append(tc_w)
            tc_w.set(qn("w:w"), str(width))
            tc_w.set(qn("w:type"), "dxa")
            set_cell_margins(cell)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER


def set_run_font(run, size=None, color=TEXT, bold=None, italic=None, name="Calibri"):
    run.font.name = name
    run._element.get_or_add_rPr().rFonts.set(qn("w:ascii"), name)
    run._element.get_or_add_rPr().rFonts.set(qn("w:hAnsi"), name)
    if size is not None:
        run.font.size = Pt(size)
    if color:
        run.font.color.rgb = RGBColor.from_string(color)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic


def set_repeat_table_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    tr_pr.append(tbl_header)


def add_page_number(paragraph, prefix="Pagina "):
    paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = paragraph.add_run(prefix)
    set_run_font(run, size=9, color=MUTED)
    fld_char1 = OxmlElement("w:fldChar")
    fld_char1.set(qn("w:fldCharType"), "begin")
    instr_text = OxmlElement("w:instrText")
    instr_text.set(qn("xml:space"), "preserve")
    instr_text.text = " PAGE "
    fld_char2 = OxmlElement("w:fldChar")
    fld_char2.set(qn("w:fldCharType"), "end")
    run._r.append(fld_char1)
    run._r.append(instr_text)
    run._r.append(fld_char2)


def add_bottom_border(paragraph, color=BORDER, size="8"):
    p_pr = paragraph._p.get_or_add_pPr()
    p_bdr = p_pr.find(qn("w:pBdr"))
    if p_bdr is None:
        p_bdr = OxmlElement("w:pBdr")
        p_pr.append(p_bdr)
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), size)
    bottom.set(qn("w:space"), "5")
    bottom.set(qn("w:color"), color)
    p_bdr.append(bottom)


def add_numbering_definition(doc):
    numbering = doc.part.numbering_part.element
    abstract_ids = [int(x.get(qn("w:abstractNumId"))) for x in numbering.findall(qn("w:abstractNum"))]
    num_ids = [int(x.get(qn("w:numId"))) for x in numbering.findall(qn("w:num"))]
    abstract_id = max(abstract_ids or [0]) + 1
    num_id = max(num_ids or [0]) + 1

    abstract = OxmlElement("w:abstractNum")
    abstract.set(qn("w:abstractNumId"), str(abstract_id))
    multi = OxmlElement("w:multiLevelType")
    multi.set(qn("w:val"), "singleLevel")
    abstract.append(multi)
    lvl = OxmlElement("w:lvl")
    lvl.set(qn("w:ilvl"), "0")
    start = OxmlElement("w:start")
    start.set(qn("w:val"), "1")
    num_fmt = OxmlElement("w:numFmt")
    num_fmt.set(qn("w:val"), "decimal")
    lvl_text = OxmlElement("w:lvlText")
    lvl_text.set(qn("w:val"), "%1.")
    suff = OxmlElement("w:suff")
    suff.set(qn("w:val"), "tab")
    p_pr = OxmlElement("w:pPr")
    tabs = OxmlElement("w:tabs")
    tab = OxmlElement("w:tab")
    tab.set(qn("w:val"), "num")
    tab.set(qn("w:pos"), "540")
    tabs.append(tab)
    ind = OxmlElement("w:ind")
    ind.set(qn("w:left"), "540")
    ind.set(qn("w:hanging"), "270")
    spacing = OxmlElement("w:spacing")
    spacing.set(qn("w:after"), "80")
    spacing.set(qn("w:line"), "300")
    spacing.set(qn("w:lineRule"), "auto")
    p_pr.extend([tabs, ind, spacing])
    r_pr = OxmlElement("w:rPr")
    color = OxmlElement("w:color")
    color.set(qn("w:val"), BLUE)
    bold = OxmlElement("w:b")
    r_pr.extend([color, bold])
    lvl.extend([start, num_fmt, lvl_text, suff, p_pr, r_pr])
    abstract.append(lvl)
    numbering.append(abstract)

    num = OxmlElement("w:num")
    num.set(qn("w:numId"), str(num_id))
    abstract_ref = OxmlElement("w:abstractNumId")
    abstract_ref.set(qn("w:val"), str(abstract_id))
    num.append(abstract_ref)
    numbering.append(num)
    return abstract_id


def create_numbering_instance(doc, abstract_id):
    numbering = doc.part.numbering_part.element
    num_ids = [int(x.get(qn("w:numId"))) for x in numbering.findall(qn("w:num"))]
    num_id = max(num_ids or [0]) + 1
    num = OxmlElement("w:num")
    num.set(qn("w:numId"), str(num_id))
    abstract_ref = OxmlElement("w:abstractNumId")
    abstract_ref.set(qn("w:val"), str(abstract_id))
    lvl_override = OxmlElement("w:lvlOverride")
    lvl_override.set(qn("w:ilvl"), "0")
    start_override = OxmlElement("w:startOverride")
    start_override.set(qn("w:val"), "1")
    lvl_override.append(start_override)
    num.extend([abstract_ref, lvl_override])
    numbering.append(num)
    return num_id


def apply_numbering(paragraph, num_id):
    p_pr = paragraph._p.get_or_add_pPr()
    num_pr = p_pr.find(qn("w:numPr"))
    if num_pr is None:
        num_pr = OxmlElement("w:numPr")
        p_pr.append(num_pr)
    ilvl = OxmlElement("w:ilvl")
    ilvl.set(qn("w:val"), "0")
    num_id_el = OxmlElement("w:numId")
    num_id_el.set(qn("w:val"), str(num_id))
    num_pr.extend([ilvl, num_id_el])


def set_picture_alt(paragraph, description):
    drawings = paragraph._p.xpath(".//wp:docPr")
    for doc_pr in drawings:
        doc_pr.set("descr", description)
        doc_pr.set("title", description)


def configure_styles(doc):
    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Calibri"
    normal._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
    normal._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
    normal.font.size = Pt(11)
    normal.font.color.rgb = RGBColor.from_string(TEXT)
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.25

    for style_name, size, before, after, color in (
        ("Title", 30, 0, 8, NAVY),
        ("Subtitle", 14, 0, 10, MUTED),
        ("Heading 1", 16, 18, 10, BLUE),
        ("Heading 2", 13, 14, 7, BLUE),
        ("Heading 3", 12, 10, 5, NAVY),
    ):
        style = styles[style_name]
        style.font.name = "Calibri"
        style._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
        style._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor.from_string(color)
        style.font.bold = style_name != "Subtitle"
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.keep_with_next = True

    caption = styles["Caption"]
    caption.font.name = "Calibri"
    caption._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
    caption._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
    caption.font.size = Pt(9)
    caption.font.italic = False
    caption.font.color.rgb = RGBColor.from_string(MUTED)
    caption.paragraph_format.space_before = Pt(2)
    caption.paragraph_format.space_after = Pt(7)
    caption.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER

    if "Callout" not in styles:
        callout = styles.add_style("Callout", WD_STYLE_TYPE.PARAGRAPH)
    else:
        callout = styles["Callout"]
    callout.font.name = "Calibri"
    callout._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
    callout._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
    callout.font.size = Pt(10.5)
    callout.font.color.rgb = RGBColor.from_string(NAVY)
    callout.paragraph_format.left_indent = Inches(0.15)
    callout.paragraph_format.right_indent = Inches(0.15)
    callout.paragraph_format.space_before = Pt(5)
    callout.paragraph_format.space_after = Pt(8)
    callout.paragraph_format.line_spacing = 1.15


def shade_paragraph(paragraph, fill=PALE_BLUE, border=BLUE):
    p_pr = paragraph._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    p_pr.append(shd)
    p_bdr = OxmlElement("w:pBdr")
    left = OxmlElement("w:left")
    left.set(qn("w:val"), "single")
    left.set(qn("w:sz"), "18")
    left.set(qn("w:space"), "6")
    left.set(qn("w:color"), border)
    p_bdr.append(left)
    p_pr.append(p_bdr)


def add_callout(doc, label, text, caution=False):
    p = doc.add_paragraph(style="Callout")
    shade_paragraph(p, fill="FFF6E5" if caution else PALE_BLUE, border="D98600" if caution else BLUE)
    r = p.add_run(f"{label}: ")
    set_run_font(r, size=10.5, color=RED if caution else NAVY, bold=True)
    r = p.add_run(text)
    set_run_font(r, size=10.5, color=TEXT)
    return p


def add_steps(doc, steps, abstract_id):
    num_id = create_numbering_instance(doc, abstract_id)
    for text in steps:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.25
        apply_numbering(p, num_id)
        r = p.add_run(text)
        set_run_font(r, size=10.5, color=TEXT)


def add_bullets(doc, items):
    for item in items:
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.left_indent = Inches(0.375)
        p.paragraph_format.first_line_indent = Inches(-0.188)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.25
        r = p.add_run(item)
        set_run_font(r, size=10.5, color=TEXT)


def add_screenshot(doc, filename, caption, width=6.15):
    path = CAPTURAS / filename
    if not path.exists():
        raise FileNotFoundError(path)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.keep_with_next = True
    run = p.add_run()
    run.add_picture(str(path), width=Inches(width))
    set_picture_alt(p, caption)
    cp = doc.add_paragraph(caption, style="Caption")
    cp.paragraph_format.keep_with_next = False


def new_page(doc, title, subtitle=None):
    doc.add_page_break()
    p = doc.add_paragraph(title, style="Heading 1")
    p.paragraph_format.space_before = Pt(0)
    if subtitle:
        sub = doc.add_paragraph()
        sub.paragraph_format.space_after = Pt(8)
        r = sub.add_run(subtitle)
        set_run_font(r, size=10.5, color=MUTED, italic=True)


def add_module_table(doc):
    rows = [
        ("Meu Perfil", "Identificação do consultor e rota de atendimento"),
        ("Minha Empresa", "Dados institucionais e logos usadas nos formulários"),
        ("Empresas", "Cadastro e pesquisa dos clientes atendidos"),
        ("Visitas", "Registro do atendimento e assinatura do cliente"),
        ("Relatórios", "Consultas por rota, data, frequência e atraso"),
        ("Configurações", "Avisos, backup, restauração e dados locais"),
    ]
    table = doc.add_table(rows=1, cols=2)
    set_table_geometry(table, [2350, 7010], indent_dxa=120)
    headers = ("Área", "Finalidade")
    for idx, text in enumerate(headers):
        cell = table.rows[0].cells[idx]
        set_cell_shading(cell, NAVY)
        p = cell.paragraphs[0]
        r = p.add_run(text)
        set_run_font(r, size=10, color=WHITE, bold=True)
    set_repeat_table_header(table.rows[0])
    for label, detail in rows:
        cells = table.add_row().cells
        for idx, text in enumerate((label, detail)):
            set_cell_shading(cells[idx], WHITE if len(table.rows) % 2 else LIGHT)
            p = cells[idx].paragraphs[0]
            r = p.add_run(text)
            set_run_font(r, size=9.5, color=NAVY if idx == 0 else TEXT, bold=(idx == 0))
    return table


def build():
    doc = Document()
    section = doc.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.top_margin = Inches(1)
    section.right_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.header_distance = Inches(0.492)
    section.footer_distance = Inches(0.492)
    section.different_first_page_header_footer = True
    doc.settings.odd_and_even_pages_header_footer = True
    configure_styles(doc)
    num_id = add_numbering_definition(doc)

    # Running header and footer.
    header_p = section.header.paragraphs[0]
    header_p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    header_p.paragraph_format.space_after = Pt(2)
    r = header_p.add_run("FACILITE  |  Manual do Usuario")
    set_run_font(r, size=9, color=MUTED, bold=True)
    add_bottom_border(header_p)
    even_header_p = section.even_page_header.paragraphs[0]
    even_header_p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    even_header_p.paragraph_format.space_after = Pt(2)
    r = even_header_p.add_run("FACILITE  |  Manual do Usuario")
    set_run_font(r, size=9, color=MUTED, bold=True)
    add_bottom_border(even_header_p)
    add_page_number(section.footer.paragraphs[0])
    add_page_number(section.even_page_footer.paragraphs[0])
    first_footer = section.first_page_footer.paragraphs[0]
    first_footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = first_footer.add_run("FACILITE - Versao 1.0.0")
    set_run_font(r, size=9, color=MUTED)

    # Cover: editorial_cover pattern, adapted to the Facilite brand.
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(18)
    p.add_run().add_picture(str(LOGO), width=Inches(1.75))
    set_picture_alt(p, "Logotipo do aplicativo Facilite")

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(7)
    r = p.add_run("MANUAL DO USUARIO")
    set_run_font(r, size=30, color=NAVY, bold=True)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(18)
    r = p.add_run("Guia passo a passo para cadastro, visitas, assinaturas e relatorios")
    set_run_font(r, size=14, color=BLUE, bold=True)

    add_screenshot(doc, "01_inicio.png", "Tela inicial do Facilite com os principais atalhos.", width=5.6)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(8)
    r = p.add_run("Versao 1.0.0  |  Agosto de 2026")
    set_run_font(r, size=10, color=MUTED)

    # Page 2.
    new_page(doc, "1. Antes de comecar", "Configure os cadastros-base antes de registrar a primeira visita.")
    add_callout(
        doc,
        "Ordem recomendada",
        "preencha Meu Perfil, cadastre Minha Empresa com as duas logos e depois inclua as empresas clientes.",
    )
    add_steps(
        doc,
        [
            "Abra o menu lateral pelo icone no canto superior esquerdo.",
            "Cadastre o perfil completo do consultor, incluindo a rota.",
            "Em Minha Empresa, informe os dados institucionais e adicione a logo pequena e a marca d'agua.",
            "Cadastre pelo menos uma empresa cliente para liberar o fluxo de visitas.",
        ],
        num_id,
    )
    add_screenshot(doc, "16_menu_lateral.png", "Menu lateral com acesso a Minha Empresa, Configuracoes e suporte.", width=5.65)
    add_module_table(doc)

    # Page 3.
    new_page(doc, "2. Configurar o perfil do consultor")
    add_steps(
        doc,
        [
            "Na tela inicial, selecione Meu Perfil.",
            "Toque em Editar Perfil.",
            "Preencha nome, e-mail, WhatsApp e rota; a foto e opcional.",
            "Selecione Salvar e confirme os dados exibidos na tela de perfil.",
        ],
        num_id,
    )
    add_screenshot(doc, "02_meu_perfil.png", "Resumo do perfil do consultor.", width=4.9)
    add_screenshot(doc, "03_editar_perfil.png", "Formulario para editar os dados do consultor.", width=4.9)

    # Page 4.
    new_page(doc, "3. Cadastrar a empresa do consultor")
    add_callout(
        doc,
        "Pre-requisito",
        "a logo pequena e a marca d'agua sao obrigatorias para salvar ou atualizar um formulario de visita.",
        caution=True,
    )
    add_steps(
        doc,
        [
            "Abra o menu lateral e selecione o botao de empresa abaixo do perfil.",
            "Adicione a Logo Pequena e a Logo Marca d'Agua.",
            "Preencha nome, endereco, numero, bairro, cidade, estado e e-mail.",
            "Opcionalmente, informe telefones e a mensagem que aparecera no formulario.",
            "Selecione Salvar.",
        ],
        num_id,
    )
    add_screenshot(doc, "17_minha_empresa.png", "Tela Minha Empresa com logos e dados institucionais.", width=5.9)

    # Page 5.
    new_page(doc, "4. Consultar e cadastrar empresas clientes")
    add_steps(
        doc,
        [
            "Na tela inicial, selecione Cadastrar Empresa.",
            "Use a pesquisa para localizar uma empresa por codigo ou nome fantasia.",
            "Para adicionar um cliente, selecione o botao +.",
            "Depois de salvar, confira codigo, telefone e cidade no cartao da empresa.",
        ],
        num_id,
    )
    add_screenshot(doc, "04_cadastro_empresa.png", "Lista de empresas sem cadastros e botao para adicionar.", width=4.9)
    add_screenshot(doc, "06_empresas_cadastradas.png", "Empresa cadastrada e pronta para ser usada em visitas.", width=4.9)

    # Page 6.
    new_page(doc, "5. Preencher uma nova empresa")
    add_screenshot(doc, "05_nova_empresa.png", "Formulario Nova Empresa.", width=5.8)
    add_bullets(
        doc,
        [
            "Campos obrigatorios: nome fantasia, proprietario, cidade, estado, endereco, numero, e-mail, celular e codigo de referencia.",
            "O codigo de referencia aceita apenas numeros e ajuda na pesquisa e identificacao do cliente.",
            "Use Anotacoes para registrar informacoes complementares que apoiem o atendimento.",
            "Finalize em Salvar; para abandonar as alteracoes, use Cancelar.",
        ],
    )

    # Page 7.
    new_page(doc, "6. Iniciar uma visita")
    add_steps(
        doc,
        [
            "Na tela inicial, selecione Visita In Loco.",
            "Pesquise o cliente pelo codigo ou nome, se necessario.",
            "Observe a data da ultima visita; Nunca visitada identifica clientes sem historico.",
            "Selecione o cartao da empresa para abrir o Formulario de Visita.",
        ],
        num_id,
    )
    add_screenshot(doc, "07_visitas.png", "Lista de clientes disponiveis para visita.", width=6.0)
    add_callout(doc, "Dica", "o filtro Lote de Visitas por Data ajuda a localizar atendimentos por periodo.")

    # Page 8.
    new_page(doc, "7. Registrar as informacoes da visita")
    add_screenshot(doc, "08_formulario_visita.png", "Etapa Informacoes do Formulario de Visita.", width=5.85)
    add_steps(
        doc,
        [
            "Confirme a empresa e os dados do consultor exibidos no cabecalho do formulario.",
            "Informe o protocolo, quando existir, e o nome do solicitante.",
            "Revise a data da visita e digite horario inicial e final.",
            "Descreva o atendimento ou use Inserir Texto Predefinido para aproveitar um texto salvo.",
            "Selecione Proximo para validar os campos e abrir a assinatura.",
        ],
        num_id,
    )

    # Page 9.
    new_page(doc, "8. Coletar a assinatura e salvar")
    add_steps(
        doc,
        [
            "Entregue o dispositivo ao cliente e solicite a assinatura na area branca.",
            "Selecione Confirmar Assinatura e verifique a mensagem de confirmacao.",
            "Se necessario, use Limpar Assinatura e repita a coleta.",
            "Selecione Salvar no canto superior direito para concluir a visita.",
        ],
        num_id,
    )
    add_screenshot(doc, "09_assinatura.png", "Area de coleta da assinatura do cliente.", width=4.95)
    add_screenshot(doc, "10_assinatura_confirmada.png", "Assinatura confirmada antes do salvamento.", width=4.95)
    add_callout(doc, "Importante", "o perfil do consultor, Minha Empresa e as duas logos devem estar completos.", caution=True)

    # Page 10.
    new_page(doc, "9. Consultar relatorios")
    add_screenshot(doc, "11_relatorios.png", "Menu de relatorios do Facilite.", width=5.85)
    add_bullets(
        doc,
        [
            "Clientes da Rota: lista os clientes vinculados ao percurso informado no perfil.",
            "Visita de Clientes Por Data: filtra atendimentos dentro de um periodo.",
            "Clientes Que Nao Visita a N Dias: identifica clientes que precisam de retorno.",
            "Clientes Mais Visitados e Menos Visitados: compara a frequencia no periodo escolhido.",
        ],
    )
    add_callout(doc, "Boa pratica", "revise os cadastros e as visitas antes de gerar o relatorio.")

    # Page 11.
    new_page(doc, "10. Gerar um relatorio por periodo")
    add_steps(
        doc,
        [
            "Abra Relatorios e selecione Visita de Clientes Por Data.",
            "Informe a Data Inicial e a Data Final no formato DD/MM/AAAA.",
            "Selecione Gerar.",
            "Confira o resultado e use as opcoes de compartilhamento ou exportacao disponibilizadas pelo dispositivo.",
        ],
        num_id,
    )
    add_screenshot(doc, "12_relatorio_por_data.png", "Janela de filtro do relatorio de visitas por data.", width=6.05)

    # Page 12.
    new_page(doc, "11. Criar textos predefinidos")
    add_steps(
        doc,
        [
            "Na tela inicial, selecione Textos Predefinidos.",
            "Selecione + para abrir a janela Novo Texto.",
            "Digite um modelo reutilizavel e selecione Salvar.",
            "No formulario de visita, use Inserir Texto Predefinido para escolher o modelo desejado.",
        ],
        num_id,
    )
    add_screenshot(doc, "14_novo_texto_predefinido.png", "Janela para criar um novo texto predefinido.", width=4.9)
    add_screenshot(doc, "15_texto_salvo.png", "Texto salvo e disponivel para reutilizacao.", width=4.9)
    add_callout(doc, "Dica", "use textos objetivos e revise os detalhes especificos de cada atendimento antes de salvar a visita.")

    # Page 13.
    new_page(doc, "12. Configurar avisos e proteger os dados")
    add_screenshot(doc, "18_configuracoes.png", "Configuracoes de aviso, backup, restauracao e armazenamento local.", width=5.75)
    add_steps(
        doc,
        [
            "Abra o menu lateral e selecione Configuracoes.",
            "Defina os Dias para aviso e selecione Salvar.",
            "Em Backup, escolha se deseja incluir o historico de visitas e assinaturas.",
            "Selecione Fazer Backup Agora e guarde o arquivo JSON em local seguro.",
            "Para restaurar, selecione Selecionar Backup e escolha um arquivo criado pelo proprio Facilite.",
        ],
        num_id,
    )
    add_callout(doc, "Atencao", "os dados ficam armazenados localmente no dispositivo; mantenha backups regulares.", caution=True)

    # Page 14.
    new_page(doc, "13. Suporte e checklist de uso")
    add_screenshot(doc, "19_fale_conosco.png", "Tela Fale Conosco com os canais de suporte.", width=5.35)
    p = doc.add_paragraph("Checklist antes de encerrar o atendimento", style="Heading 2")
    p.paragraph_format.keep_with_next = True
    add_bullets(
        doc,
        [
            "O perfil do consultor esta completo e atualizado.",
            "Minha Empresa possui os dados obrigatorios e as duas logos.",
            "O cliente foi cadastrado com codigo de referencia correto.",
            "Data, horarios, solicitante e descricao da visita foram revisados.",
            "A assinatura foi confirmada antes de selecionar Salvar.",
            "Um backup recente foi armazenado em local seguro.",
        ],
    )
    add_callout(doc, "Suporte", "abra Fale Conosco no menu lateral para acessar os canais exibidos pelo aplicativo.")

    # Core properties and save.
    doc.core_properties.title = "Manual do Usuario - Facilite"
    doc.core_properties.subject = "Guia passo a passo do aplicativo Facilite"
    doc.core_properties.author = "FACILITE"
    doc.core_properties.keywords = "Facilite, manual, visitas, consultor, relatorios"
    doc.core_properties.comments = "Documento elaborado com dados ficticios para demonstracao."
    update_fields = OxmlElement("w:updateFields")
    update_fields.set(qn("w:val"), "true")
    doc.settings.element.append(update_fields)
    doc.save(OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    build()
