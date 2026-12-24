// AURA Pad — app para Windows e macOS. © 2026 Thiago Rodrigo Galvão (Ledix Plugins). Todos os direitos reservados. ID: AURA-PD-TRG-2026
// Abre a interface web embutida (com todos os sons, funciona offline) pelo protocolo aura://
const { app, BrowserWindow, Menu, protocol, net, session, shell, ipcMain, dialog, powerSaveBlocker } = require('electron');
const path = require('path'), fs = require('fs');
const { pathToFileURL } = require('url');
const upd = require('./updater');

// ---- atualização sem reinstalar: a interface nova (sem os sons) é baixada, conferida pela assinatura e aplicada só quando o usuário clica
const SHELL_API = 1;                                   // versão da "casca" do app; pacotes que exigem casca maior pedem reinstalação
const UPDATE_URL = 'https://github.com/ledixplugins/pad/releases/latest/download/aura-update.json';
const UPDATE_PUB = `-----BEGIN PUBLIC KEY-----
MCowBQYDK2VwAyEAQ6ac8lR007PjBwt5JbqmVGEcDVl2ImdBWkZ0UHKB45k=
-----END PUBLIC KEY-----`;
const updBase = () => path.join(app.getPath('userData'), 'web-update');
let ativa = null, buildEmbutido = 0, versaoEmbutida = '0', ultimo = null;   // ultimo: resultado da procura feita ao abrir (disponivel/programa)

protocol.registerSchemesAsPrivileged([{ scheme: 'aura', privileges: { standard: true, secure: true, supportFetchAPI: true, corsEnabled: true, stream: true } }]);
if (!app.requestSingleInstanceLock()) app.quit();

ipcMain.handle('aura:open', (e, u) => { if (/^https:\/\/ledixplugins\.com\.br\//.test(u) || /^https:\/\/github\.com\/ledixplugins\/pad\//.test(u)) shell.openExternal(u); });
ipcMain.handle('aura:update:ready', () => { upd.confirmarInicio(updBase()); return { build: ativa ? ativa.build : buildEmbutido, version: ativa ? ativa.version : versaoEmbutida, status: ultimo ? Object.assign({}, ultimo, { texto: undefined }) : null }; });
ipcMain.handle('aura:update:apply', () => {            // só acontece quando o usuário clica em "Atualizar"
  if (!ultimo || ultimo.estado !== 'disponivel') return false;
  if (!upd.instalar({ texto: ultimo.texto, base: updBase(), chavePublica: UPDATE_PUB, shellApi: SHELL_API })) return false;
  app.relaunch(); app.exit(0); return true;
});
// interface e sons: dentro do instalador (fora do asar, para ler os áudios direto do disco)
const webRoot = () => app.isPackaged ? path.join(process.resourcesPath, 'web') : path.join(__dirname, '..', 'app');

// Procura atualização UMA vez, ao abrir o app (sem baixar nem aplicar nada). Se houver, o app mostra o ícone "nova versão".
async function verificarAtualizacao() {
  const r = await upd.procurar({ url: UPDATE_URL, base: updBase(), chavePublica: UPDATE_PUB, shellApi: SHELL_API, buildAtual: ativa ? ativa.build : buildEmbutido, versaoAtual: ativa ? ativa.version : versaoEmbutida,
    buscar: async u => { const x = await net.fetch(u, { headers: { 'Cache-Control': 'no-cache' } }); if (!x.ok) throw new Error('http ' + x.status); return x.text(); } });
  if (r.estado !== 'disponivel' && r.estado !== 'programa') return r;
  ultimo = r;
  for (const w of BrowserWindow.getAllWindows()) w.webContents.send('aura:update:status', Object.assign({}, r, { texto: undefined }));
  return r;
}
function createWindow() {
  const win = new BrowserWindow({ width: 1280, height: 800, minWidth: 900, minHeight: 560, backgroundColor: '#0b0a09', title: 'AURA Pad',
    icon: path.join(__dirname, '..', 'build', 'icon.png'),
    webPreferences: { preload: path.join(__dirname, 'preload.js'), contextIsolation: true, nodeIntegration: false, sandbox: true, backgroundThrottling: false, autoplayPolicy: 'no-user-gesture-required' } });
  win.loadURL('aura://app/index.html');
  win.webContents.setWindowOpenHandler(({ url }) => { if (/^https:\/\/ledixplugins\.com\.br\//.test(url)) shell.openExternal(url); return { action: 'deny' }; });
  win.webContents.on('will-navigate', (e, url) => { if (!url.startsWith('aura://')) e.preventDefault(); });
}
app.whenReady().then(() => {
  const root = webRoot();
  try { const b = JSON.parse(fs.readFileSync(path.join(root, 'build.json'), 'utf8')); buildEmbutido = b.build || 0; versaoEmbutida = b.version || '0'; } catch (e) { console.warn('build.json', e.message); }
  try { ativa = upd.raizAtiva(updBase(), UPDATE_PUB, SHELL_API); if (ativa && ativa.build <= buildEmbutido) ativa = null; } catch (e) { ativa = null; }
  protocol.handle('aura', req => {        // a interface atualizada vale primeiro; os sons vêm sempre do instalador
    const p = decodeURIComponent(new URL(req.url).pathname);
    for (const r of (ativa ? [ativa.dir, root] : [root])) {
      const f = path.normalize(path.join(r, p));
      if (!f.startsWith(r)) return new Response('', { status: 403 });
      if (fs.existsSync(f) && fs.statSync(f).isFile()) return net.fetch(pathToFileURL(f).toString());
    }
    return new Response('', { status: 404 });
  });
  session.defaultSession.setPermissionRequestHandler((wc, perm, cb) => cb(['midi', 'midiSysex', 'fullscreen', 'wakeLock', 'screen-wake-lock'].includes(perm)));
  session.defaultSession.setPermissionCheckHandler((wc, perm) => ['midi', 'midiSysex', 'fullscreen', 'wakeLock', 'screen-wake-lock'].includes(perm));
  powerSaveBlocker.start('prevent-display-sleep');      // a tela não apaga no meio do culto
  const about = () => dialog.showMessageBox({ type: 'info', title: 'Sobre o AURA Pad', message: 'AURA Pad ' + app.getVersion(), detail: 'Criado por Thiago Rodrigo Galvão\n© 2026 Ledix Plugins · Todos os direitos reservados\nID: AURA-PD-TRG-2026\n\nhttps://ledixplugins.com.br/aurapad/' });
  Menu.setApplicationMenu(Menu.buildFromTemplate([
    ...(process.platform === 'darwin' ? [{ label: 'AURA Pad', submenu: [{ label: 'Sobre o AURA Pad', click: about }, { type: 'separator' }, { role: 'hide', label: 'Ocultar' }, { role: 'hideOthers', label: 'Ocultar outros' }, { type: 'separator' }, { role: 'quit', label: 'Sair' }] }] : []),
    { label: 'Exibir', submenu: [{ role: 'togglefullscreen', label: 'Tela cheia' }, { role: 'reload', label: 'Recarregar' }, { role: 'zoomIn', label: 'Aumentar' }, { role: 'zoomOut', label: 'Diminuir' }, { role: 'resetZoom', label: 'Tamanho normal' }] },
    { label: 'Ajuda', submenu: [{ label: 'Site do AURA Pad', click: () => shell.openExternal('https://ledixplugins.com.br/aurapad/') }, ...(process.platform !== 'darwin' ? [{ label: 'Sobre', click: about }] : [])] }]));
  createWindow();
  setTimeout(() => verificarAtualizacao().catch(() => {}), 4000);      // procura atualização uma vez, pouco depois de abrir
  app.on('activate', () => { if (!BrowserWindow.getAllWindows().length) createWindow(); });
});
app.on('second-instance', () => { const w = BrowserWindow.getAllWindows()[0]; if (w) { if (w.isMinimized()) w.restore(); w.focus(); } });
app.on('window-all-closed', () => { if (process.platform !== 'darwin') app.quit(); });
