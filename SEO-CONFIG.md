# Configuração de SEO antes da publicação

O domínio `https://DOMINIO-DO-SITE.example` é apenas um marcador reservado e **deve ser substituído pela URL pública oficial** antes de colocar o site em produção.

Faça uma substituição global, sem barra no final do domínio:

- procurar: `https://DOMINIO-DO-SITE.example`
- substituir por: `https://www.dominio-oficial.com.br`

Confira estes arquivos após a troca:

- `index.html`
- `colaboradores.html`
- `servicos.html`
- `quem-somos.html`
- `robots.txt`
- `sitemap.xml`

Depois da publicação, valide o sitemap e envie sua URL no Google Search Console. O domínio `.example` é reservado para documentação e não aponta para um site real.

A rota `identidade-corporativa.html` é mantida apenas como compatibilidade e aponta para `quem-somos.html`; não deve entrar no sitemap.
