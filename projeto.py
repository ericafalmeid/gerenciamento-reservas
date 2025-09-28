import flet as ft
from flet import (
    Page,
    Text,
    TextField,
    ElevatedButton,
    ListView,
    Column,
    Row,
    Dropdown,
    DatePicker,
    AlertDialog,
    Icons,
    Container,
    Colors,
    BoxShadow,
    Offset,
)
from datetime import datetime, timedelta, date


class Pessoa:
    def __init__(self, nome, telefone, email):
        self.__nome = nome
        self.__telefone = telefone
        self.__email = email

    @property
    def nome(self):
        return self.__nome

    @property
    def telefone(self):
        return self.__telefone

    @property
    def email(self):
        return self.__email

    def exibir_informacoes(self):
        return f"Nome: {self.nome}, Telefone: {self.telefone}, Email: {self.email}"


class Cliente(Pessoa):
    _id_counter = 1

    def __init__(self, nome, telefone, email):
        super().__init__(nome, telefone, email)
        self.__id = Cliente._id_counter
        Cliente._id_counter += 1

    @property
    def id(self):
        return self.__id

    def exibir_informacoes(self):
        return f"ID: {self.id} | {super().exibir_informacoes()}"


class Quarto:
    def __init__(self, numero, tipo, preco_diaria):
        self.__numero = numero
        self.__tipo = tipo
        self.__preco_diaria = preco_diaria
        self.__disponivel = True

    @property
    def numero(self):
        return self.__numero

    @property
    def tipo(self):
        return self.__tipo

    @property
    def preco_diaria(self):
        return self.__preco_diaria

    @property
    def disponivel(self):
        return self.__disponivel

    @disponivel.setter
    def disponivel(self, valor):
        self.__disponivel = valor


class Reserva:
    def __init__(self, cliente, quarto, check_in, check_out):
        self.__cliente = cliente
        self.__quarto = quarto
        self.__check_in = check_in
        self.__check_out = check_out
        self.__status = "Ativa"

    @property
    def cliente(self):
        return self.__cliente

    @property
    def quarto(self):
        return self.__quarto

    @property
    def check_in(self):
        return self.__check_in

    @property
    def check_out(self):
        return self.__check_out

    @property
    def status(self):
        return self.__status

    @status.setter
    def status(self, valor):
        self.__status = valor


class GerenciadorDeReservas:
    def __init__(self):
        self.clientes = []
        self.quartos = {
            "Single": [],
            "Double": [],
            "Suite": []
        }
        self.reservas = []

    def adicionar_quarto(self, tipo, preco_diaria):
        if len(self.quartos[tipo]) < 10:
            numero_quarto = len(self.quartos[tipo]) + 1 + (100 if tipo == "Single" else 200 if tipo == "Double" else 300)
            quarto = Quarto(numero_quarto, tipo, preco_diaria)
            self.quartos[tipo].append(quarto)

    def adicionar_cliente(self, cliente):
        self.clientes.append(cliente)

    def obter_quarto(self, numero):
        try:
            numero_int = int(numero)
        except Exception:
            return None
        for lista in self.quartos.values():
            for q in lista:
                if q.numero == numero_int:
                    return q
        return None

    def obter_cliente(self, cliente_id):
        try:
            cid = int(cliente_id)
        except Exception:
            return None
        for c in self.clientes:
            if c.id == cid:
                return c
        return None

    def criar_reserva(self, cliente_id, quarto_numero, check_in, check_out):
        quarto = self.obter_quarto(quarto_numero)
        cliente = self.obter_cliente(cliente_id)

        if not cliente:
            return False, "Cliente inválido."
        if not quarto:
            return False, "Quarto inválido."
        if not quarto.disponivel:
            return False, "Quarto não disponível."
        reserva = Reserva(cliente, quarto, check_in, check_out)
        self.reservas.append(reserva)
        quarto.disponivel = False
        return True, "Reserva criada com sucesso!"

    def cancelar_reserva(self, reserva):
        if reserva in self.reservas:
            reserva.status = "Cancelada"
            reserva.quarto.disponivel = True

    def listar_reservas_ativas(self):
        return [r for r in self.reservas if r.status == "Ativa"]

    def todos_quartos(self):
        todos = []
        for lista in self.quartos.values():
            todos.extend(lista)
        return todos


def main(page: Page):
    page.title = "Refúgio dos Sonhos - Gerenciamento de Reservas"
    page.vertical_alignment = "start"
    page.padding = 20
    page.window.width = 950
    page.window.height = 700
    page.bgcolor = Colors.BLUE_GREY_900

    gerenciador = GerenciadorDeReservas()

    for _ in range(10):
        gerenciador.adicionar_quarto("Single", 150)
        gerenciador.adicionar_quarto("Double", 200)
        gerenciador.adicionar_quarto("Suite", 350)

    list_quartos = ListView(expand=True, spacing=8, padding=10)
    list_clientes = ListView(expand=True, spacing=8, padding=10)
    list_reservas = ListView(expand=True, spacing=8, padding=10)

    container_list_quartos = Container(list_quartos, bgcolor=Colors.BLUE_GREY_800, border_radius=8, padding=10, expand=True)
    container_list_clientes = Container(list_clientes, bgcolor=Colors.BLUE_GREY_800, border_radius=8, padding=10, expand=True)
    container_list_reservas = Container(list_reservas, bgcolor=Colors.BLUE_GREY_800, border_radius=8, padding=10, expand=True)

    def atualizar_lista_quartos():
        list_quartos.controls.clear()
        for q in gerenciador.todos_quartos():
            status = "Disponível" if q.disponivel else "Ocupado"
            color = Colors.GREEN_300 if q.disponivel else Colors.RED_300
            list_quartos.controls.append(
                Text(f"Quarto {q.numero} - {q.tipo} - R${q.preco_diaria:.2f} - {status}", color=color, size=16)
            )
        page.update()

    def atualizar_lista_clientes():
        list_clientes.controls.clear()
        for c in gerenciador.clientes:
            list_clientes.controls.append(Text(c.exibir_informacoes(), size=16, color=Colors.WHITE))
        page.update()

    def atualizar_lista_reservas():
        list_reservas.controls.clear()
        for r in gerenciador.listar_reservas_ativas():
            info = f"Reserva: Cliente {r.cliente.nome}, Quarto {r.quarto.numero}, {r.check_in.strftime('%d/%m/%Y')} até {r.check_out.strftime('%d/%m/%Y')}"
            btn_cancelar = ElevatedButton(
                "Cancelar",
                icon=Icons.CANCEL,
                bgcolor=Colors.RED_700,
                color=Colors.WHITE,
                on_click=lambda e, res=r: cancelar_reserva(res),
            )
            row = Row([Text(info, expand=1, size=16, color=Colors.WHITE), btn_cancelar])
            list_reservas.controls.append(row)
        page.update()

    def cancelar_reserva(reserva):
        gerenciador.cancelar_reserva(reserva)
        atualizar_lista_quartos()
        atualizar_lista_reservas()
        snack = ft.SnackBar(Text("Reserva cancelada com sucesso!"), bgcolor=Colors.GREEN_700)
        page.overlay.append(snack)
        snack.open = True
        page.update()

    # Form cliente
    input_nome = TextField(label="Nome", width=320, color=Colors.WHITE, bgcolor=Colors.BLUE_GREY_700)
    input_telefone = TextField(label="Telefone", width=320, color=Colors.WHITE, bgcolor=Colors.BLUE_GREY_700)
    input_email = TextField(label="E-mail", width=320, color=Colors.WHITE, bgcolor=Colors.BLUE_GREY_700)

    def mostrar_dialogo(titulo, mensagem, cor):
        dialog = AlertDialog(
            title=Text(titulo, color=cor),
            content=Text(mensagem, color=Colors.WHITE),
            actions=[ElevatedButton("OK", on_click=lambda e: fechar_dialogo(dialog))],
            bgcolor=Colors.BLUE_GREY_800,
        )
        page.overlay.append(dialog)
        dialog.open = True
        page.update()

    def fechar_dialogo(dialog):
        dialog.open = False
        page.update()

    def adicionar_cliente_click(e):
        nome = input_nome.value.strip()
        telefone = input_telefone.value.strip()
        email = input_email.value.strip()
        if nome and telefone and email:
            cliente = Cliente(nome, telefone, email)
            gerenciador.adicionar_cliente(cliente)
            input_nome.value, input_telefone.value, input_email.value = "", "", ""
            atualizar_lista_clientes()
            atualizar_dropdowns()
            snack = ft.SnackBar(Text("Cliente adicionado com sucesso!"), bgcolor=Colors.GREEN_700)
            page.overlay.append(snack)
            snack.open = True
            page.update()
        else:
            mostrar_dialogo("Erro", "Preencha todos os campos do cliente.", Colors.RED_700)

    btn_add_cliente = ElevatedButton("Adicionar Cliente", on_click=adicionar_cliente_click, bgcolor=Colors.BLUE_700)
    form_cliente = Container(content=Column([input_nome, input_telefone, input_email, btn_add_cliente], spacing=10, width=350), bgcolor=Colors.BLUE_GREY_800, padding=15, border_radius=8)

    # Form reserva
    dropdown_clientes = Dropdown(label="Cliente", width=320, color=Colors.WHITE, bgcolor=Colors.BLUE_GREY_700)
    dropdown_quartos = Dropdown(label="Quarto", width=320, color=Colors.WHITE, bgcolor=Colors.BLUE_GREY_700)
    dp_check_in = DatePicker()
    input_dias = TextField(label="Dias de estadia", width=320, color=Colors.WHITE, bgcolor=Colors.BLUE_GREY_700, keyboard_type=ft.KeyboardType.NUMBER, value="1")
    dp_check_out = DatePicker(disabled=True)
    valor_reserva_label = Text("Valor Total da Reserva: R$0.00", color=Colors.WHITE)

    def to_date(v):
        if isinstance(v, date): return v
        if isinstance(v, datetime): return v.date()
        if isinstance(v, str):
            try: return datetime.fromisoformat(v).date()
            except: return None
        return None

    def atualizar_dropdowns():
        dropdown_clientes.options.clear()
        for c in gerenciador.clientes:
            dropdown_clientes.options.append(ft.dropdown.Option(str(c.id), c.exibir_informacoes()))
        dropdown_clientes.value = None
        dropdown_quartos.options.clear()
        for q in gerenciador.todos_quartos():
            status = "Disponível" if q.disponivel else "Ocupado"
            label = f"Quarto {q.numero} - {q.tipo} - {status} - R${q.preco_diaria:.2f}"
            dropdown_quartos.options.append(ft.dropdown.Option(str(q.numero), label))
        dropdown_quartos.value = None
        page.update()

    def calcular_check_out(e=None):
        try:
            dias = int(input_dias.value)
            if dias < 1: dias = 1
        except: dias = 1
        check_in_date = to_date(dp_check_in.value)
        if check_in_date:
            check_out_date = check_in_date + timedelta(days=dias)
            dp_check_out.value = check_out_date
            if dropdown_quartos.value:
                quarto = gerenciador.obter_quarto(dropdown_quartos.value)
                if quarto:
                    valor_total = quarto.preco_diaria * dias
                    valor_reserva_label.value = f"Valor Total da Reserva: R${valor_total:.2f}"
        page.update()

    dp_check_in.on_change = calcular_check_out
    input_dias.on_change = calcular_check_out
    dropdown_quartos.on_change = calcular_check_out

    def criar_reserva_click(e):
        cliente_id = dropdown_clientes.value
        quarto_numero = dropdown_quartos.value
        check_in_date = to_date(dp_check_in.value)
        check_out_date = to_date(dp_check_out.value)
        if not cliente_id or not quarto_numero or not check_in_date or not check_out_date:
            mostrar_dialogo("Erro", "Preencha todos os campos.", Colors.RED_700)
            return
        sucesso, msg = gerenciador.criar_reserva(int(cliente_id), int(quarto_numero), check_in_date, check_out_date)
        if sucesso:
            atualizar_lista_quartos()
            atualizar_lista_reservas()
            atualizar_dropdowns()
            snack = ft.SnackBar(Text(msg), bgcolor=Colors.GREEN_700)
            page.overlay.append(snack)
            snack.open = True
        else:
            mostrar_dialogo("Erro", msg, Colors.RED_700)
        page.update()

    btn_criar_reserva = ElevatedButton("Criar Reserva", on_click=criar_reserva_click, bgcolor=Colors.BLUE_700)
    form_reserva = Container(content=Column([dropdown_clientes, dropdown_quartos, Text("Check-in"), dp_check_in, input_dias, Text("Check-out"), dp_check_out, valor_reserva_label, btn_criar_reserva], spacing=10, width=380), bgcolor=Colors.BLUE_GREY_800, padding=15, border_radius=8)

    # Navegação
    conteudo = Column(expand=True, spacing=20)
    def mostrar_tela_quartos(e): conteudo.controls[:] = [Text("Quartos Disponíveis:", color=Colors.WHITE), container_list_quartos]; atualizar_lista_quartos(); page.update()
    def mostrar_tela_clientes(e): conteudo.controls[:] = [Text("Clientes Cadastrados:", color=Colors.WHITE), container_list_clientes, Text("Adicionar novo cliente:", color=Colors.WHITE), form_cliente]; atualizar_lista_clientes(); page.update()
    def mostrar_tela_reservas(e): conteudo.controls[:] = [Text("Reservas Ativas:", color=Colors.WHITE), container_list_reservas, Text("Criar nova reserva:", color=Colors.WHITE), form_reserva]; atualizar_lista_reservas(); atualizar_dropdowns(); page.update()

    nav = Row([ElevatedButton("Quartos", on_click=mostrar_tela_quartos, bgcolor=Colors.BLUE_700), ElevatedButton("Clientes", on_click=mostrar_tela_clientes, bgcolor=Colors.BLUE_700), ElevatedButton("Reservas", on_click=mostrar_tela_reservas, bgcolor=Colors.BLUE_700)], alignment="spaceEvenly", spacing=10, height=50)

    page.add(nav, conteudo)
    atualizar_lista_quartos(); atualizar_lista_clientes(); atualizar_dropdowns()
    dp_check_in.value = date.today(); calcular_check_out()
    mostrar_tela_quartos(None)


ft.app(target=main)
