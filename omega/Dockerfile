# Quantum Evolution Core Dockerfile
FROM nvidia/cuda:12.0-runtime-ubuntu20.04

# Установка системных зависимостей
RUN apt-get update && apt-get install -y \
    python3.9 \
    python3-pip \
    git \
    wget \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Установка Python зависимостей
COPY requirements.txt .
RUN pip3 install -r requirements.txt

# Создание рабочей директории
WORKDIR /app

# Копирование исходного кода
COPY . .

# Создание пользователя
RUN useradd -m -u 1000 quantum
USER quantum

# Экспорт портов
EXPOSE 8080 9090 6379

# Запуск системы
CMD ["python3", "main.py", "--mode", "quantum-evolution"]
