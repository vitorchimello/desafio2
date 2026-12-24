Reflexão sobre Defesa: documentar medidas de prevenção e defesa (antivírus, firewall, sandboxing, conscientização do usuário).

Um antivírus com proteção comportamental detectaria o keylogger ao identificar a chamada pynput.keyboard.Listener acessando o teclado globalmente,
ou o ransomware ao identificar os.walk criptografando muitos arquivos em pouco tempo

Firewall controle de tráfego de rede que permite ou bloqueia conexões com base em regras.
Uma regra de firewall de saída bloqueando conexões SMTP (porta 587) para processos não autorizados impediria o envio do log capturado pelo keylogger.

Sandboxing xecutar o programa suspeito em um ambiente isolado. Permite observar que ele tenta abrir uma conexão SMTP e capturar teclas, sem comprometer o sistema hospedeiro.

Um usuário treinado não executa um arquivo .exe recebido por e-mail nem ignora alertas do antivírus, reduzindo a chance de instalação do keylogger.
