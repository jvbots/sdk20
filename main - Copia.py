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
    bot.send_message(chat_id=1669361447, text=f'Usuário {"@" + message.chat.username if message.chat.username else message.chat.full_name} (ID: {message.chat.id}) enviou /start')
    bot.send_message(
        message.chat.id,
        '✅ Bem vindo a venda de Sessões para TELEGRAM do JV \n\n Vendemos SESSÕES para uso por 11.00 R$ \n\n  As sessões são criadas e cada unidade é vendida apenas para um único cliente, quando você compra, ela é entregue automaticamente e depois é removida do bot.\n\n As sessões são criadas utilizando Proxy rotativo, Foto, Username e API ID e HASH. \n\n 💎 Vídeo ensinando a comprar no bot: https://bit.ly/ComprandoNObot',
        reply_markup=quick_markup(
            {
               '📊 Veja o preço e informação sobre as sessões': {'callback_data': 'price_table'},
                '📦 COMPRAR SESSÕES AQUECIDAS': {'callback_data': 'buy_session'},
                '📲 INSTAGRAM - JV.Bots': {
                    'url': 'https://www.instagram.com/jv.bots/'
                },
                '❤️ Compre REAÇÕES e Membros FAKE para Telegam': {
                    'url': 'www.leadsstore.me'
                },
                '📲 PACK DE PROGRAMAS E FERRAMENTAS 19.99 R$ ': {
                    'url': 'https://t.me/digitaljvbots2'
                },
                '💻 Robô de Leads que importa sessões - PC (97 R$ - Trimestral)': {
                    'url': 'https://www.clickproduto.com.br/y3cl2nu'
                },
                '💻 Super Robô de Leads para Celular ': {
                    'url': 'https://www.clickproduto.com.br/y6jx5jp'
                },
                '🧿 Aprendendo a usar o Robô de Leads - JVBots': {
                    'url': 'https://www.youtube.com/watch?v=U9XWyYOvzaM&list=PL2eRmabvuSPyQn1exHw72bbohYFZQJF1s'
                },
            },
            row_width=1,
        ),
    )

@bot.callback_query_handler(func=lambda c: c.data == 'price_table')
def price_table(callback_query):
    bot.send_message(
        callback_query.message.chat.id,
        '📋 O preço ATUAL das sessões é de 11.00 R$ \n\n São sessões AQUECIDAS! \n\n📊 As sessões são criadas utilizando Proxy rotativo, Foto, Username e API ID e HASH. \n\n⚠️ Veja abaixo o vídeo ensinando a colocar API ID e HASH nas contas na hora de importar as sessões, https://bit.ly/MudandoAPI. \n\n Se houver alguma sessão banida na importacão contate o suporte para repor a sessão banida com o vídeo de importacão seguindo as instrucões abaixo:\n\n🏮 INSTRUÇÕES DO VÍDEO: Ao comprar a conta e receber você terá 1 Hora para gravar o vídeo mostrando:\n\n🏮 O Horário da compra e a entrega das sessões pelo bot no Telegram, os dados do PIX utilizados no pagamento, e a tentativa de importar as sessões no seu Robô (Mostrando a informacão de banimento da sessão) e envie o vídeo para o Suporte! (Link do suporte: https://api.whatsapp.com/send?phone=5584998493595 )\n\n⚠️ O vídeo deverá seguir as instruções anteriores, caso não siga, você não terá reembolso!\n\n Não nos responsabilizamos por banimentos depois de importar contas no Robô, Cada usuário deve aprender a manusear e utilizar suas sessões! \n\n ✅ Clique no botão COMPRAR SESSÕES para fazer suas compras! Boas compras 😊',
        reply_markup=quick_markup(
            {
                'Voltar 🔙': {'callback_data': 'return'},
            }
        ),
    )

@bot.callback_query_handler(func=lambda c: c.data == 'buy_session')
def buy_session(callback_query):
    bot.send_message(
        callback_query.message.chat.id,
        "Selecione o tipo de sessão que deseja comprar:",
        reply_markup=quick_markup(
            {
                '🌐 Sessões Internacionais': {'callback_data': 'buy_international_session'},
                '📂 Sessões Brasileiras': {'callback_data': 'buy_normal_session'},
                'Voltar 🔙': {'callback_data': 'return'},
            },
            row_width=1,
        ),
    )

@bot.callback_query_handler(func=lambda c: c.data in ['buy_international_session', 'buy_normal_session'])
def choose_session_type(callback_query):
    session_type = "sessoes-brasil-a-venda" if callback_query.data == "buy_normal_session" else "sessoes-internacionais-a-venda"
    available_sessions = os.listdir(session_type)
    bot.send_message(callback_query.message.chat.id, f"📂 Você escolheu comprar 📂: {session_type}")
    if available_sessions:
        bot.send_message(
            callback_query.message.chat.id,
            f"Estamos com {len(available_sessions)} sessões disponíveis.",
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
            "😭 Estamos sem estoque no momento. TEREMOS NOVAS SESSÕES EM BREVE.",
            reply_markup=quick_markup(
                {
                    'Voltar 🔙': {'callback_data': 'return'},
                    '📲 EBOOK GRÁTIS - Contingência para Grupos no Telegram': {'url': 'https://t.me/digitaljvbots2'},
                    '📲 GRUPO DO WHATSZAP ': {'url': 'https://chat.whatsapp.com/HAE9rc9AYzMLlgtJRLwO1A'},
                }
            ),
        )

@bot.callback_query_handler(func=lambda c: c.data.startswith('buy_session_action:'))
def buy_session_action(callback_query):
    session_type = callback_query.data.split(':')[1]
    bot.send_message(
        callback_query.message.chat.id,
        f"Digite a quantidade de sessões que deseja comprar (Se o QR code não for gerado, mude o número e tente novamente - A senha das sessions é 123456789) \n \n ({session_type.split('-')[1].capitalize()}):",
    )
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
            'transaction_amount': (2.50 if session_type == "sessoes-internacionais-a-venda" else 11.00) * int(message.text),
            'description': 'Sessões Telegram',
            'payment_method_id': 'pix',
            'installments': 1,
            'payer.first_name': 'Sessoes jv',
            'payer.last_name': 'victor',
            'statement_descriptor': 'chipdigital',
            'payer': {
                'email': config['PAYER_EMAIL'],
            
            },
        }
        response = mercado_pago_sdk.payment().create(payment_data)['response']
        qr_code = response['point_of_interaction']['transaction_data']['qr_code']
        bot.send_message(
            message.chat.id,
            'Realize o pagamento que iremos te enviar os arquivos de sessão',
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
                session_type = 1 if session_type == "sessoes-brasil-a-venda" else 2,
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
