# PortfolioHUB — Lucca Cabrera

Repositório de portfólio acadêmico e pessoal, estruturado com boas práticas de **versionamento**, **documentação**, **colaboração** e **integração profissional**.

## 📦 Estrutura
```
/docs                  → documentação geral (guia, PR, contribuição)
/projects/academic     → projetos acadêmicos (disciplinas, exercícios, TPs)
/projects/personal     → projetos pessoais (experimentos, estudos)
/. github/workflows    → automações (CI, lint)
/assets                → imagens, logos e media para README/LinkedIn
```

## 🚀 Como começar
```bash
# 1) Clone
git clone https://github.com/<seu-usuario>/PortfolioHUB.git
cd PortfolioHUB

# 2) Configure usuário
git config user.name "Lucca Cabrera"
git config user.email "seu-email@exemplo.com"

# 3) Crie sua branch de trabalho
git checkout -b feature/primeiro-projeto

# 4) Commit inicial
git add .
git commit -m "feat: estrutura inicial do PortfolioHUB"
git push -u origin feature/primeiro-projeto

# 5) Abra um Pull Request no GitHub para a branch main
```
> Dica: mantenha commits **pequenos e descritivos** (convencional commits).

## 🔗 Integrações
- **GitHub Pages**: publicar `/projects/personal/portfolio-web` como página estática.
- **LinkedIn**: adicionar os projetos na seção *Projetos* e no *Featured* com links para o repositório e GitHub Pages.
- **YouTube**: breve apresentação do repositório (script em `docs/presentation/script.md`).

## ✅ Checklist de entrega intermediária
- [ ] Estrutura organizada (pastas por projeto)
- [ ] README em cada projeto
- [ ] Pelo menos 1 projeto **acadêmico** e 1 **pessoal** com histórico de commits
- [ ] Fork + PR em um repositório público (ver `docs/collab/fork-pr-demo.md`)
- [ ] Integração com LinkedIn documentada (`docs/linkedin/guia.md`)
- [ ] Apresentação curta (YouTube) com highlights (`docs/presentation/script.md`)

> Última atualização: 2025-10-18
