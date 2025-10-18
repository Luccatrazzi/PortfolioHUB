def greet(name: str) -> str:
    return f"Olá, {name}! Bem-vindo ao PortfolioHUB."

if __name__ == "__main__":
    who = input("Seu nome: ")
    print(greet(who))
