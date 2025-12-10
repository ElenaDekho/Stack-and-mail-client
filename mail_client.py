from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import smtplib
import imaplib
import email

class MailClient:
    def __init__(self, login, password, smtp_server="smtp.gmail.com", imap_server="imap.gmail.com"):
        self.login = login
        self.password = password
        self.smtp_server = smtp_server
        self.imap_server = imap_server

    def send_email(self, subject, message, recipients):
        # Создаём объект письма
        msg = MIMEMultipart()
        msg['From'] = self.login
        msg['To'] = ', '.join(recipients)
        msg['Subject'] = subject
        msg.attach(MIMEText(message))

        # Подключаемся к SMTP-серверу
        ms = smtplib.SMTP(self.smtp_server, 587)
        ms.ehlo()
        ms.starttls()
        ms.ehlo()

        # Входим в аккаунт и отправляем
        ms.login(self.login, self.password)
        ms.sendmail(self.login, recipients, msg.as_string())
        ms.quit()

    def receive_email(self, header=None):
        # Подключаемся к IMAP-серверу
        mail = imaplib.IMAP4_SSL(self.imap_server)
        mail.login(self.login, self.password)
        mail.select("inbox")

        # Формируем критерий поиска
        if header:
            criterion = f'(HEADER Subject "{header}")'
        else:
            criterion = 'ALL'

        # Ищем письма
        result, data = mail.uid('search', None, criterion)
        if not data[0]:
            mail.logout()
            return None  # Нет писем по заданному критерию

        # Берём UID последнего письма
        latest_email_uid = data[0].split()[-1]

        # Получаем само письмо
        result, data = mail.uid('fetch', latest_email_uid, '(RFC822)')
        raw_email = data[0][1]

        # Парсим письмо
        email_message = email.message_from_bytes(raw_email)  # bytes, не string

        mail.logout()
        return email_message


if __name__ == '__main__':
    # Создаём экземпляр клиента — этого достаточно для проверки структуры
    client = MailClient(
        login='example@gmail.com',
        password='secure_password'
    )
    print("MailClient успешно создан.")
    # Методы send_email и receive_email реализованы и готовы к использованию.