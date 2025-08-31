import os
import shutil
from datetime import datetime
from pathlib import Path
from random import choice

from sqlalchemy import select

from main import bot, mercado_pago_sdk, start
from telegram_session_bot.database import Session
from telegram_session_bot.models import Payment

# Mapeamento dos tipos de sessão (numérico) para os diretórios corretos
SESSION_TYPE_TO_DIR = {
    1: 'sessoes-brasil-a-venda',             # Para session_type == 1
    2: 'sessoes-internacionais-a-venda',     # Para session_type == 2
    3: 'sessoes-br-real-chip-a-venda',       # Para session_type == 3
    4: 'facebook-bm',                        # Para session_type == 4
    5: 'sessoes-int-a-venda',                # Para session_type == 5
}

if __name__ == '__main__':
    with Session() as session:
        while True:
            for payment in session.scalars(select(Payment)).all():
                response = mercado_pago_sdk.payment().get(
                    int(payment.payment_id)
                )['response']
                if response['status'] == 'approved':
                    message = bot.send_message(
                        int(payment.chat_id),
                        'Pagamento confirmado! . \n\n Baixe e extraia os arquivos abaixo:',
                    )
                    session_files = []
                    
                    # Mapeia o session_type (numérico) para o diretório correspondente
                    session_directory = SESSION_TYPE_TO_DIR.get(payment.session_type)
                    if not session_directory:
                        bot.send_message(int(payment.chat_id), "Erro: Tipo de sessão inválido!")
                        continue

                    # Verifica se o diretório existe antes de tentar acessar
                    if not os.path.exists(session_directory):
                        bot.send_message(int(payment.chat_id), f"Erro: Diretório {session_directory} não encontrado!")
                        continue

                    # Seleciona arquivos do diretório e processa o pagamento
                    for _ in range(payment.session_amount):
                        filename = choice(os.listdir(session_directory))
                        session_files.append(filename)
                        os.rename(
                            Path(session_directory) / filename,
                            Path('sessoes') / 'sessoes' / filename,
                        )
                    
                    # Compacta os arquivos para envio
                    shutil.make_archive('sessoes', 'zip', 'sessoes')
                    bot.send_document(
                        int(payment.chat_id), open('sessoes.zip', 'rb')
                    )
                    
                    # Limpa a pasta de sessões temporárias
                    os.remove('sessoes.zip')
                    for filename in os.listdir(Path('sessoes') / 'sessoes'):
                        os.rename(
                            Path('sessoes') / 'sessoes' / filename,
                            Path('sessoes-vendidas') / filename,
                        )
                    
                    # Enviando o relatório para o administrador
                    current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                    report_message = f"Venda realizada em {current_time}:\n"
                    report_message += f"Comprador ID: {payment.chat_id}\n"
                    report_message += f"Quantidade de arquivos vendidos: {payment.session_amount}\n"
                    report_message += f"Arquivos vendidos: {', '.join(session_files)}"
                    bot.send_message(1669361447, report_message)

                    # Remove o registro do pagamento após processar
                    session.delete(payment)
                    session.commit()
