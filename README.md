# MCP Build Server

Bu proje, Ollama üzerinde çalışan bir LLM (llama3.2:1b) ile MCP sunucusu arasında köprü kuran basit bir yapıdır.

## Dosyalar

- `server.py`: MCP sunucusu ve DuckDuckGo arama aracını içerir
- `test-client.py`: MCP sunucusunu test etmek için basit bir istemci
- `ollama_client.py`: Ollama LLM ile etkileşim kurmak için basit istemci
- `llm_mcp_bridge.py`: LLM ve MCP sunucusu arasında köprü kuran istemci

## Kurulum

1. Gerekli bağımlılıkları yükleyin:
   ```bash
   pip install fastmcp requests
   ```

2. Ollama'yı yüklediğinizden emin olun:
   ```bash
   ollama list
   ```
   
3. Eğer `llama3.2:1b` modeli yoksa yükleyin:
   ```bash
   ollama pull llama3.2:1b
   ```

## Kullanım

### 1. MCP Sunucusunu Çalıştırmak
Terminalde aşağıdaki komutu çalıştırın:
```bash
python server.py
```

### 2. Ollama ile Doğrudan Konuşmak
Yeni bir terminalde aşağıdaki komutu çalıştırın:
```bash
python ollama_client.py
```

### 3. LLM ve MCP Köprüsünü Kullanmak
Yeni bir terminalde aşağıdaki komutu çalıştırın:
```bash
python llm_mcp_bridge.py
```

Bu scriptte iki komut vardır:
- Normal sorular doğrudan LLM'e gider: `Ne haber?` gibi
- MCP arama aracı kullanmak için: `search Python nedir?` gibi

### 4. MCP Sunucusunu Test Etmek
Yeni bir terminalde aşağıdaki komutu çalıştırın:
```bash
python test-client.py
```

## Örnek Kullanım

### MCP Köprüsü ile:
```
You: Merhaba nasılsın?
LLM Response: Merhaba! Ben bir yapay zeka asistanıyım, size nasıl yardımcı olabilirim?

You: search Türkiye'nin başkenti neresidir?
MCP Search Result: [DuckDuckGo'dan alınan sonuçlar]
```

## Notlar

- MCP sunucusu çalışırken `llm_mcp_bridge.py` veya `test-client.py` çalıştırılabilir
- Ollama servisi `ollama serve` komutu ile başlatılmış olmalıdır
- `search` komutu ile başlayan sorgular MCP sunucusundaki arama aracını kullanır
- Diğer tüm sorgular doğrudan Ollama LLM'ye yönlendirilir