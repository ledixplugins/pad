// Ponte segura entre o app e o sistema. © 2026 Thiago Rodrigo Galvão (Ledix Plugins).
const { contextBridge, ipcRenderer } = require('electron');
contextBridge.exposeInMainWorld('auraDesktop', {
  openExternal: u => ipcRenderer.invoke('aura:open', u),
  update: {
    ready: () => ipcRenderer.invoke('aura:update:ready'),                 // avisa que a interface abriu bem; devolve {build, version, status}
    apply: () => ipcRenderer.invoke('aura:update:apply'),                 // só quando o usuário clica em Atualizar
    onStatus: cb => ipcRenderer.on('aura:update:status', (e, r) => cb(r))
  }
});
