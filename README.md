# AURA Pad

Pads contínuos, bateria em pads, StageLab (teclado), metrônomo, setlist e MIDI para louvor ao vivo.
Web: https://pad.ledixplugins.com.br · Apps para Windows e macOS: [última Release](https://github.com/ledixplugins/pad/releases/latest)

| Onde | O que é |
|---|---|
| `index.html`, `style.css`, `app.js` | interface, motor de áudio, MIDI, setlist |
| `stagelab.js`, `knob.js`, `pager.js` | teclado de palco, knobs, listas em páginas (nada rola) |
| `update.js`, `apoie.js` | só no app instalado: selo NOVA VERSÃO e botão APOIE |
| `catalog.json`, `audio/`, `sf/` | catálogo e sons (o instrumento Pad usa o som de `strings.bin`) |
| `sw.js`, `manifest.webmanifest` | uso sem internet na versão web |
| `AURA-Pad-Pacote-Pads.json` | exemplo de pacote para "Importar pacote" |
| `desktop/` | app Electron, instaladores, `novidades.json`; ver `desktop/ATUALIZACAO.md` |
| `tools/` | gera a atualização assinada e a camada visual (`tools/visual/DESIGN.md`) |

Rodar: `python3 -m http.server 8123` nesta pasta e abrir http://localhost:8123/ no Chrome.
Testar a atualização: `node tests/atualizacao.js`.
Publicar: nova entrada no topo de `desktop/novidades.json`, mesma versão em `desktop/package.json` e `VERSAO` no workflow, novo `V` em `sw.js`, push em `main`.

© 2026 Thiago Rodrigo Galvão (Ledix Plugins). Todos os direitos reservados. Veja `LICENSE`.
