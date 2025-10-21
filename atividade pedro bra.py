<!DOCTYPE html>
<html lang="pt-br">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Portfólio - Carlos Mendes</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>

  <!-- Cabeçalho -->
  <header>
    <h1>Carlos Mendes</h1>
    <p>Desenvolvedor de Sistemas</p>
    <nav>
      <ul>
        <li><a href="#sobre">Sobre</a></li>
        <li><a href="#projetos">Projetos</a></li>
        <li><a href="#habilidades">Habilidades</a></li>
        <li><a href="#contato">Contato</a></li>
      </ul>
    </nav>
  </header>

  <!-- Conteúdo principal -->
  <main>
    
    <!-- Seção Sobre -->
    <section id="sobre">
      <h2>Sobre o Carlos</h2>
      <p>Sou um desenvolvedor de sistemas com experiência em criação de aplicações web e backend. Tenho paixão por tecnologia, resolução de problemas e desenvolvimento contínuo.</p>
    </section>

    <!-- Seção Projetos -->
    <section id="projetos">
      <h2>Projetos</h2>
      <article>
        <h3>Sistema de Tarefas</h3>
        <p>Aplicação para gerenciamento de tarefas com criação, edição e exclusão. Desenvolvido com HTML, CSS, JavaScript e Python.</p>
      </article>
      <article>
        <h3>Página de Portfólio</h3>
        <p>Site responsivo com HTML5 semântico, CSS moderno e estrutura clara para apresentação de projetos e habilidades.</p>
      </article>
    </section>

    <!-- Seção Habilidades -->
    <section id="habilidades">
      <h2>Habilidades</h2>
      <ul>
        <li>HTML</li>
        <li>CSS</li>
        <li>JavaScript</li>
        <li>Python</li>
        <li>SQL</li>
      </ul>
    </section>

  </main>

  <!-- Conteúdo complementar -->
  <aside>
    <h3>Dica Técnica</h3>
    <p>Usar tags semânticas melhora a acessibilidade e a indexação do seu site!</p>
  </aside>

  <!-- Rodapé -->
  <footer id="contato">
    <p>Contato: <a href="mailto:carlosmendes@email.com">carlosmendes@email.com</a></p>
    <p>© 2025 Carlos Mendes. Todos os direitos reservados.</p>
  </footer>

</body>
</html>

/* Reset básico */
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

/* Corpo geral */
body {
  font-family: Arial, sans-serif;
  line-height: 1.6;
  background-color: #f7f9fc;
  color: #333;
  padding: 20px;
}

/* Cabeçalho */
header {
  background-color: #002b5c;
  color: white;
  padding: 30px 20px;
  text-align: center;
}

header h1 {
  font-size: 32px;
  margin-bottom: 10px;
}

header p {
  font-size: 18px;
  margin-bottom: 15px;
}

header nav ul {
  list-style: none;
  display: flex;
  justify-content: center;
  flex-wrap: wrap;
  gap: 15px;
}

header nav ul li a {
  color: #ffffff;
  text-decoration: none;
  font-weight: bold;
}

main {
  background: white;
  padding: 30px;
  margin-top: 20px;
  border-radius: 10px;
  box-shadow: 0 0 10px rgba(0,0,0,0.1);
}

section {
  margin-bottom: 40px;
}

h2 {
  color: #002b5c;
  margin-bottom: 10px;
}

article {
  background-color: #e9f1f7;
  padding: 15px;
  margin-bottom: 15px;
  border-left: 4px solid #002b5c;
  border-radius: 5px;
}

ul {
  list-style-type: disc;
  padding-left: 20px;
}

aside {
  background-color: #d0ebff;
  padding: 15px;
  margin-top: 20px;
  border-left: 4px solid #0c4f8a;
  border-radius: 5px;
}

footer {
  margin-top: 30px;
  text-align: center;
  padding: 20px;
  background-color: #002b5c;
  color: white;
  border-radius: 5px;
}

footer a {
  color: #aee0ff;
  text-decoration: none;
}
