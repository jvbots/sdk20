import os
from pathlib import Path
from uuid import uuid4

import mercadopago
import qrcode
from telebot import TeleBot
from telebot.util import quick_markup

from telegram_session_bot.config import config
from telegram_session_bot.database import Session
from telegram_session_bot.models import Payment

bot = TeleBot(config['BOT_TOKEN'])
mercado_pago_sdk = mercadopago.SDK(config['MERCADO_PAGO_ACCESS_TOKEN'])


@bot.message_handler(commands=['start', 'help'])
def start(message):
    user_id = message.chat.id
    bot.send_message(chat_id=1669361447, text=f'Usuário com ID {user_id} enviou /start')
    bot.send_message(
        message.chat.id,
        '✅ Bem vindo a venda de Sessões para TELEGRAM do JV \n\nVendemos SESSÕES para uso por 9.50 e 11.00 R$ do BRASIL \n As sessões são criadas e cada unidade é vendida apenas para um único cliente, quando você compra, ela é entregue automaticamente e depois é removida do bot.\n\n Também vendemos BMs para FACEBOOK, e Base de dados de grupos do telegram, para você conseguir extrair membros possuindo mais links de mais grupos aos quais não conseguiu procurar sozinho. \n\n 💎 Vídeo ensinando a comprar no bot: https://www.youtube.com/watch?v=NaTTLSjkITs',
        reply_markup=quick_markup(
            {
               '📊 Veja o preço e informação sobre as sessões': {'callback_data': 'price_table'},
                '📦📦📦 COMPRAR SESSÕES AQUECIDAS 📦📦📦': {'callback_data': 'buy_session'},
                '📲 VEJA NOSSAS REFERÊNCIAS NO INSTAGRAM - JV.Bots': {
                    'url': 'https://www.instagram.com/jv.bots/'
                },
                '❤️ Compre REAÇÕES e Membros FAKE para Telegram': {
                    'url': 'www.leadsstore.me'
                },
                '🌐 Base de dados GRUPOS para Extração (811 grupos atualmente) 19.99 R$': {
                    'callback_data': 'buy_international_session'
                },
                '💻 Melhor Robô de Leads para COMPUTADOR (97 R$)': {
                    'url': 'https://www.clickproduto.com.br/y3cl2nu'
                },
                '💻 Super Robô de Leads para Celular ': {
                    'url': 'https://www.clickproduto.com.br/y6jx5jp'
                },
                '🧿 Robô de Repasse do TELEGRAM': {
                    'url': 'https://www.clickproduto.com.br/roboderepasse'
                },
                'Conheça nossos produtos e serviços - JVBots': {
                    'url': 'https://t.me/digitaljvbots2'
                },'🔥 Renovação BOT DE REPASSE Mensalidade': {
                    'callback_data': 'buy_facebook_bm'
                },
            },
            row_width=1,
        ),
    )

@bot.callback_query_handler(func=lambda c: c.data == 'price_table')
def price_table(callback_query):
    bot.send_message(
        callback_query.message.chat.id,
        '📋 O preço ATUAL das sessões é de 9.50 e 11 R$ do BRASIL \n\n São sessões AQUECIDAS! \n\n📊 As sessões são criadas utilizando Proxy rotativo, e API ID e HASH. \n\n Se houver alguma sessão banida na importacão contate o suporte para repor a sessão banida com o vídeo de importacão seguindo as instrucões abaixo:\n\n🏮 INSTRUÇÕES DO VÍDEO: Ao comprar a conta e receber você terá 1 Hora para gravar o vídeo mostrando:\n\n🏮 O Horário da compra e a entrega das sessões pelo bot no Telegram, os dados do PIX utilizados no pagamento, e a tentativa de importar as sessões no seu Robô (Mostrando a informacão de banimento da sessão) e envie o vídeo para o Suporte! (Link do suporte: https://api.whatsapp.com/send?phone=5584998493595 )\n\n⚠️ O vídeo deverá seguir as instruções anteriores, caso não siga, você não terá reembolso!\n\n Não nos responsabilizamos por banimentos depois de importar contas no Robô, Cada usuário deve aprender a manusear e utilizar suas sessões! \n\n \n \n Sessões Internacionais são usadas para DISPARO NO PRIVADO, criação de BOTS e REAÇÕES, normalmente elas só disparam para 1 ou 3 membros POR DIA. Para adicionar membros é melhor comprar BR. \n \n ✅ Clique no botão COMPRAR SESSÕES para fazer suas compras! Boas compras 😊',
        reply_markup=quick_markup(
            {
                'Voltar 🔙': {'callback_data': 'return'},
            }
        ),
    )
    
@bot.callback_query_handler(func=lambda c: c.data == 'diferenças')
def diferenças(callback_query):
    bot.send_message(
        callback_query.message.chat.id,
        '📋 A diferença entre o número de Telegram de 9.50 e 11 reais é o fornecedor em que ele foi criado \n\n  ✅ COMPRE SUA SESSÃO ABAIXO ✅ ',
        reply_markup=quick_markup(
            {
                '🌐 Base de dados GRUPOS para Extração (848 grupos atualmente) 19.99 R$': {'callback_data': 'buy_international_session'},
                '📂 Sessões BR (9.50 R$)': {'callback_data': 'buy_normal_session'},
                '📂 Sessões BR (11.00 R$)': {'callback_data': 'buy_br_real_chip_session'},
                '🔥 ENTRE NO GRUPO DO WHATSAPP E VEJA QUANDO TERÁ SESSÕES': {'url': 'https://chat.whatsapp.com/HAE9rc9AYzMLlgtJRLwO1A'},
                'Voltar 🔙': {'callback_data': 'return'},
            },
            row_width=1,
        ),
    )

@bot.callback_query_handler(func=lambda c: c.data == 'buy_session')
def buy_session(callback_query):
    bot.send_message(
        callback_query.message.chat.id,
        "Selecione o tipo de sessão que deseja comprar:",
        reply_markup=quick_markup(
            {
                '🌐 Base de dados GRUPOS para Extração (848 grupos atualmente) 19.99 R$': {'callback_data': 'buy_international_session'},
                '📂 Sessões BR   9.50 R$': {'callback_data': 'buy_normal_session'},
                '📂 Sessões BR   11.00 R$': {'callback_data': 'buy_br_real_chip_session'},
                '🔥 Robô de Repasse do Telegram': {'url': 'https://clickproduto.com.br/roboderepasse'},
                '🔥 Robô de Leads para PC': {'url': 'https://clickproduto.com.br/y3cl2nu'},
                'Voltar 🔙': {'callback_data': 'return'},
            },
            row_width=1,
        ),
    )

@bot.callback_query_handler(func=lambda c: c.data in [
    'buy_international_session',
    'buy_normal_session',
    'buy_br_real_chip_session',
    'buy_facebook_bm',
    'buy_int_session'
])
def choose_session_type(callback_query):
    session_type = (
        "sessoes-brasil-a-venda" if callback_query.data == "buy_normal_session" else
        "sessoes-br-real-chip-a-venda" if callback_query.data == "buy_br_real_chip_session" else
        "sessoes-internacionais-a-venda" if callback_query.data == "buy_international_session" else
        "facebook-bm" if callback_query.data == "buy_facebook_bm" else
        "sessoes-int-a-venda"
    )

    available_sessions = os.listdir(session_type)

    # Mensagem personalizada conforme o tipo de sessão
    if session_type == "facebook-bm":
        msg = (
            "📂 Você escolheu comprar 📂 a Renovação do bot de repasse do telegram (MENSALIDADE).\n\n"
            "✅ Após a compra, você receberá um arquivo contendo o A chave serial para renovar seu bot.\n"
            "💸 Valor: 30.00 R$.\n\n"
            "⚠️ Compre apenas 1 unidade, você receberá o link diretamente após o pagamento."
        )
    elif session_type == "sessoes-int-a-venda":
        msg = (
            f"Estamos com {len(available_sessions)} sessões disponíveis."
        )
    elif session_type in ["sessoes-internacionais-a-venda"]:
        msg = (
            "📂 Você escolheu comprar 📂 a base de dados de grupos para extração no Telegram.\n\n"
            "📌 A base é atualizada semanalmente ou a cada 15 dias para remoção de grupos inválidos ou adição de novos grupos.\n"
            "💸 Valor: 19.99 R$.\n\n"
            "⚠️ Compre apenas 1 unidade, você receberá o arquivo com o **link de acesso** para renovar sua mensalidade do bot.\n"
            "🔢 Abaixo pode mostrar que há vários acessos, mas você só precisa de 1."
        )
    else:
        msg = f"📂 Você escolheu comprar 📂: {session_type}"

    bot.send_message(callback_query.message.chat.id, msg)

    if available_sessions:
        quantidade_msg = (
        f"Estamos com {len(available_sessions)} acessos à base disponíveis."
        if session_type == "sessoes-internacionais-a-venda" else
        f"Estamos com {len(available_sessions)} Renovações disponíveis."
        if session_type == "facebook-bm" else
        f"Estamos com {len(available_sessions)} sessões disponíveis."
        if session_type in ["sessoes-brasil-a-venda", "sessoes-br-real-chip-a-venda", "sessoes-int-a-venda"] else
        f"Estamos com {len(available_sessions)} itens disponíveis."
    )
        bot.send_message(
            callback_query.message.chat.id,
            quantidade_msg,
            reply_markup=quick_markup(
                {
                    'Comprar': {'callback_data': f'buy_session_action:{session_type}'},
                    'Voltar 🔙': {'callback_data': 'return'},
                },
                row_width=1,
            ),
        )
    else:
        bot.send_message(
            callback_query.message.chat.id,
            "😭 Estamos sem estoque no momento. TEREMOS NOVAS SESSÕES EM BREVE. \n\n  Entre no grupo do WHATSAPP para saber quando teremos novas sessões.  \n\n  Veja nossas referências no INSTAGRAM abaixo! ",
            reply_markup=quick_markup(
                {
                    'Voltar 🔙': {'callback_data': 'return'},
                    '🔥 INSTAGRAM JVBOTS': {'url': 'https://instagram.com/jv.bots'},
                    '📲 GRUPO DO WHATSZAP ': {'url': 'https://chat.whatsapp.com/HAE9rc9AYzMLlgtJRLwO1A'},
                    '📲 ENCOMENDE SESSÕES NO PRIVADO ': {'url': 'https://api.whatsapp.com/send?phone=5584998493595'},
                }
            ),
        )

@bot.callback_query_handler(func=lambda c: c.data.startswith('buy_session_action:'))
def buy_session_action(callback_query):
    session_type = callback_query.data.split(':')[1]
    
    if session_type == "sessoes-internacionais-a-venda":
        message = "Digite a quantidade de acessos que deseja comprar (Se o QR code não for gerado, tente novamente)"
    
    elif session_type == "facebook-bm":
        message = "Digite a quantidade de LICENSAS que deseja comprar (Se o QR code não for gerado, mude o número e tente novamente)"
    
    else:
        message = (
            f"Digite a quantidade de sessões que deseja comprar "
            f"(Se o QR code não for gerado, mude o número e tente novamente - "
            f"Se for session e tiver senha, ela é 12345678999x ou 12345678999X \n\n"
            f"({session_type.split('-')[1].capitalize()}):"
        )

    bot.send_message(callback_query.message.chat.id, message)
    bot.register_next_step_handler(callback_query.message, on_session_amount, session_type)

def on_session_amount(message, session_type):
    try:
        available_sessions = os.listdir(session_type)
        if (
            int(message.text) > len(available_sessions)
            or int(message.text) <= 0
        ):
            bot.send_message(
                message.chat.id,
                f"Digite uma quantidade de 1 a {len(available_sessions)}",
            )
            bot.register_next_step_handler(message, on_session_amount, session_type)
            return
        payment_data = {
            'transaction_amount': (
                19.99 if session_type == "sessoes-internacionais-a-venda" else
                30.00 if session_type == "sessoes-int-a-venda" else
                15.00 if session_type == "facebook-bm" else
                10.00 if session_type == "sessoes-br-real-chip-a-venda" else
                9.00
            ) * int(message.text),
            'description': 'Sessões Telegram',
            'payment_method_id': 'pix',
            'installments': 1,
            'payer.first_name': 'Sessoes jv',
            'payer': {
                'email': config['PAYER_EMAIL'],
            
            },
        }
        response = mercado_pago_sdk.payment().create(payment_data)['response']
        qr_code = response['point_of_interaction']['transaction_data']['qr_code']
        bot.send_message(
            message.chat.id,
            'Realize o pagamento que iremos te enviar os arquivos',
        )
        bot.send_message(message.chat.id, 'Chave Pix abaixo:')
        bot.send_message(message.chat.id, qr_code)
        qr_code_image = qrcode.make(qr_code)
        qr_code_filename = f'{uuid4()}.png'
        qr_code_image.save(qr_code_filename)
        bot.send_photo(
            message.chat.id, open(Path(qr_code_filename).absolute(), 'rb')
        )
        os.remove(Path(qr_code_filename).absolute())
        with Session() as session:
            payment = Payment(
                session_amount=int(message.text),
                chat_id=str(message.chat.id),
                payment_id=str(response['id']),
                session_type = (
                    1 if session_type == "sessoes-brasil-a-venda" else
                    2 if session_type == "sessoes-internacionais-a-venda" else
                    3 if session_type == "sessoes-br-real-chip-a-venda" else
                    4 if session_type == "facebook-bm" else
                    5 if session_type == "sessoes-int-a-venda" else
                    0  # valor padrão se não casar com nenhum conhecido
                ),
            )
            session.add(payment)
            session.commit()
    except ValueError:
        bot.send_message(message.chat.id, "Digite somente números")
        bot.register_next_step_handler(message, on_session_amount, session_type)

@bot.callback_query_handler(func=lambda c: c.data == 'return')
def return_to_menu(callback_query):
    start(callback_query.message)


if __name__ == '__main__':
    bot.infinity_polling()
