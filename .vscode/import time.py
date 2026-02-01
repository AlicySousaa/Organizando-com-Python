import time
import os
import shutil
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# --- CONFIGURAÇÃO ---
PASTA_PARA_VIGIAR = r"C:\Users\Ultra\Desktop\TRABALHOS ALINE"

EXTENSOES = {
    "Imagens": [".jpg", ".jpeg", ".png", ".gif", ".svg"],
    "Documentos": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Videos": [".mp4", ".mov", ".avi"],
    "Musicas": [".mp3", ".wav"],
    "Compactados": [".zip", ".rar", ".7z"],
}

class OrganizadorHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory:
            self.processar_arquivo(event.src_path)

    def processar_arquivo(self, caminho_arquivo):
        # Pequeno delay para o Windows liberar o arquivo após o download
        time.sleep(1)
        
        if not os.path.exists(caminho_arquivo):
            return

        nome_arquivo = os.path.basename(caminho_arquivo)
        _, extensao = os.path.splitext(nome_arquivo)
        extensao = extensao.lower()

        for pasta, lista_ext in EXTENSOES.items():
            if extensao in lista_ext:
                # Cria a pasta de destino dentro da pasta vigiada
                caminho_destino_pasta = os.path.join(PASTA_PARA_VIGIAR, pasta)
                if not os.path.exists(caminho_destino_pasta):
                    os.makedirs(caminho_destino_pasta)
                
                # Move o arquivo
                try:
                    destino_final = os.path.join(caminho_destino_pasta, nome_arquivo)
                    shutil.move(caminho_arquivo, destino_final)
                    print(f"✅ Movido: {nome_arquivo} -> {pasta}")
                except Exception as e:
                    print(f"❌ Erro ao mover {nome_arquivo}: {e}")

if __name__ == "__main__":
    # Verifica se o caminho existe antes de começar
    if not os.path.exists(PASTA_PARA_VIGIAR):
        print(f"🚨 ERRO: A pasta '{PASTA_PARA_VIGIAR}' não foi encontrada.")
        print("Verifique se o caminho está correto no topo do código.")
    else:
        event_handler = OrganizadorHandler()
        observer = Observer()
        observer.schedule(event_handler, PASTA_PARA_VIGIAR, recursive=False)
        
        print(f"👀 Monitorando: {PASTA_PARA_VIGIAR}")
        print("Pressione Ctrl+C para parar.")
        observer.start()

        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            observer.stop()
            print("\n🛑 Monitoramento encerrado.")
        observer.join()