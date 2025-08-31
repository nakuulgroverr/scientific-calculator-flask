# 🧪 Scientific Calculator (Dockerized Flask App)

This is a feature-rich, scientific web calculator built using **Python Flask** for the backend and a modern **HTML, CSS, and JavaScript** frontend. It supports advanced operations such as trigonometric functions, logarithms, exponents, square roots, and powers. The app is fully containerized with Docker.

---

## 🚀 Features

- Advanced scientific operations:
  - Trigonometry: sin, cos, tan
  - Logarithm (log base 10)
  - Exponential (eˣ)
  - Square root (√)
  - Power (^)
- Interactive and responsive UI
- Realtime expression evaluation
- Securely sandboxed backend using `math` module
- Fully Dockerized for easy deployment

---

## 📦 Prerequisites

- [Docker](https://www.docker.com/) installed on your machine

---

## 🛠️ How to Run the Application


## 📦 Prerequisites

- [Docker](https://www.docker.com/) installed on your machine


## 🛠️ Setup & Run

1. **Clone the repository**

```bash
git clone https://github.com/nakuulgroverr/scientific-calculator-flask.git
cd scientific-calculator-flask
```

1. Build the Docker Image

```bash
docker build -t scientific-calculator .
```

2. Run the Docker Container

```bash
docker run -d -p 5006:5000 --name scientific-calc scientific-calculator
```

3. Access the Application
Open your browser and navigate to:

```bash
http://localhost:5006
```

Stop and Remove the Container

```bash
docker stop scientific-calc
docker rm scientific-calc
```

