/**
 * PANDORA FRAMEWORK — WEB DASHBOARD APPLICATION JS
 * Mod by TAKIZAWA
 */

document.addEventListener('DOMContentLoaded', () => {
  // ── State Management ──────────────────────────────────────────────────────────
  const state = {
    selectedCategory: '',
    selectedStatus: 'all',
    searchQuery: '',
    systemInfo: null,
    categories: [],
    tools: [],
    isTerminalCollapsed: false,
    activeEventSource: null
  };

  // ── DOM Elements ──────────────────────────────────────────────────────────────
  const elClock = document.getElementById('clockText');
  const elSysInfo = document.getElementById('sysInfoText');
  const elStatTotalTools = document.getElementById('statTotalTools');
  const elStatInstalledTools = document.getElementById('statInstalledTools');
  const elStatPendingTools = document.getElementById('statPendingTools');
  const elStatCategories = document.getElementById('statCategories');
  const elCatTotalBadge = document.getElementById('catTotalBadge');
  const elCategoryList = document.getElementById('categoryList');
  const elToolsGrid = document.getElementById('toolsGrid');
  const elSearchInput = document.getElementById('searchInput');
  const elStatusFilters = document.getElementById('statusFilters');
  const elBtnRefresh = document.getElementById('btnRefresh');

  // Terminal DOM
  const elTerminalDrawer = document.getElementById('terminalDrawer');
  const elTerminalOutput = document.getElementById('terminalOutput');
  const elTerminalInput = document.getElementById('terminalInput');
  const elBtnRunTerminalInput = document.getElementById('btnRunTerminalInput');
  const elBtnClearTerminal = document.getElementById('btnClearTerminal');
  const elBtnToggleTerminal = document.getElementById('btnToggleTerminal');
  const elToggleTerminalIcon = document.getElementById('toggleTerminalIcon');

  // ── Clock Updater ─────────────────────────────────────────────────────────────
  function updateClock() {
    const now = new Date();
    elClock.textContent = now.toLocaleTimeString('es-ES');
  }
  setInterval(updateClock, 1000);
  updateClock();

  // ── API Fetchers ──────────────────────────────────────────────────────────────
  async function fetchSystemInfo() {
    try {
      const res = await fetch('/api/system');
      const data = await res.json();
      state.systemInfo = data;

      elSysInfo.textContent = `${data.os} (${data.arch}) | Python ${data.python_version}`;
      elStatTotalTools.textContent = data.total_tools;
      elStatInstalledTools.textContent = data.installed_tools;
      elStatPendingTools.textContent = data.total_tools - data.installed_tools;
      elStatCategories.textContent = data.total_categories;
      elCatTotalBadge.textContent = data.total_categories;
    } catch (err) {
      console.error('Error fetching system info:', err);
      elSysInfo.textContent = 'Error de Conexión';
    }
  }

  async function fetchCategories() {
    try {
      const res = await fetch('/api/categories');
      const data = await res.json();
      state.categories = data;
      renderCategories();
    } catch (err) {
      console.error('Error fetching categories:', err);
    }
  }

  async function fetchTools() {
    try {
      const params = new URLSearchParams();
      if (state.searchQuery) params.append('q', state.searchQuery);
      if (state.selectedCategory) params.append('category', state.selectedCategory);
      if (state.selectedStatus !== 'all') params.append('status', state.selectedStatus);

      const res = await fetch(`/api/tools?${params.toString()}`);
      const data = await res.json();
      state.tools = data.tools || [];
      renderTools();
    } catch (err) {
      console.error('Error fetching tools:', err);
      elToolsGrid.innerHTML = `<div style="grid-column: 1/-1; text-align: center; color: var(--color-red); padding: 2rem;">
        Error al cargar herramientas.
      </div>`;
    }
  }

  // ── Renderers ─────────────────────────────────────────────────────────────────
  function renderCategories() {
    let html = `
      <div class="category-item ${state.selectedCategory === '' ? 'active' : ''}" data-id="">
        <div class="cat-label">
          <i class="fa-solid fa-layer-group" style="color: var(--color-magenta);"></i>
          <span>Todas las Categorías</span>
        </div>
        <span class="cat-count">${state.systemInfo ? state.systemInfo.total_tools : 0}</span>
      </div>
    `;

    state.categories.forEach(cat => {
      const isActive = state.selectedCategory === cat.id;
      html += `
        <div class="category-item ${isActive ? 'active' : ''}" data-id="${cat.id}">
          <div class="cat-label">
            <i class="${cat.icon}" style="color: var(--color-cyan); width: 18px; text-align: center;"></i>
            <span>${cat.short_label}</span>
          </div>
          <span class="cat-count">${cat.installed_count}/${cat.tools_count}</span>
        </div>
      `;
    });

    elCategoryList.innerHTML = html;

    // Attach click handlers
    elCategoryList.querySelectorAll('.category-item').forEach(item => {
      item.addEventListener('click', () => {
        state.selectedCategory = item.dataset.id;
        renderCategories();
        fetchTools();
      });
    });
  }

  function renderTools() {
    if (state.tools.length === 0) {
      elToolsGrid.innerHTML = `
        <div style="grid-column: 1/-1; text-align: center; color: var(--text-muted); padding: 3rem;">
          <i class="fa-solid fa-ghost" style="font-size: 2.5rem; margin-bottom: 1rem; color: var(--color-magenta);"></i>
          <p>No se encontraron herramientas con los filtros seleccionados.</p>
        </div>
      `;
      return;
    }

    let html = '';
    state.tools.forEach(tool => {
      const isInst = tool.is_installed;
      const statusClass = isInst ? 'installed' : 'pending';
      const statusLabel = isInst ? 'INSTALADO' : 'PENDIENTE';

      let tagsHtml = '';
      if (tool.requires_root) {
        tagsHtml += `<span class="tag-badge root"><i class="fa-solid fa-shield-halved"></i> Sudo/Root</span>`;
      }
      if (tool.requires_wifi) {
        tagsHtml += `<span class="tag-badge"><i class="fa-solid fa-wifi"></i> WiFi</span>`;
      }
      if (tool.archived) {
        tagsHtml += `<span class="tag-badge" style="color: var(--color-yellow);">Archivado</span>`;
      }

      html += `
        <div class="tool-card ${statusClass}">
          <div class="tool-header">
            <div class="tool-title">${tool.title}</div>
            <span class="badge-status ${statusClass}">${statusLabel}</span>
          </div>

          <div class="tool-desc">${tool.description}</div>

          <div class="tool-meta">
            <span class="tag-badge"><i class="fa-solid fa-folder"></i> ${tool.category}</span>
            ${tagsHtml}
          </div>

          <div class="tool-actions">
            <button class="btn btn-primary" onclick="openToolPage('${tool.id}')" style="background: linear-gradient(135deg, var(--color-magenta), var(--color-cyan)); border: none; color: #fff;">
              <i class="fa-solid fa-square-poll-vertical"></i> Abrir Página
            </button>

            <button class="btn ${isInst ? 'btn-secondary' : 'btn-primary'}" onclick="runTool('${tool.id}', '${tool.title}')">
              <i class="fa-solid fa-play"></i> Ejecutar
            </button>

            ${!isInst ? `
              <button class="btn btn-primary" onclick="installTool('${tool.id}', '${tool.title}')">
                <i class="fa-solid fa-download"></i> Instalar
              </button>
            ` : `
              <button class="btn btn-secondary" onclick="updateTool('${tool.id}', '${tool.title}')" title="Actualizar">
                <i class="fa-solid fa-rotate"></i>
              </button>
            `}
          </div>
        </div>
      `;
    });

    elToolsGrid.innerHTML = html;
  }

  // ── Terminal Streaming Handler ────────────────────────────────────────────────
  window.appendTerminalOutput = function(text, isError = false) {
    if (isError) {
      elTerminalOutput.innerHTML += `<span style="color: var(--color-red);">${text}</span>`;
    } else {
      elTerminalOutput.innerHTML += text;
    }
    elTerminalOutput.scrollTop = elTerminalOutput.scrollHeight;
  };

  function expandTerminal() {
    state.isTerminalCollapsed = false;
    elTerminalDrawer.classList.remove('collapsed');
    elToggleTerminalIcon.className = 'fa-solid fa-chevron-down';
  }

  window.runStreamAPI = function(endpoint, title, payload = null) {
    expandTerminal();
    window.appendTerminalOutput(`\n\n════════════════════════════════════════════════════════════\n[PANDORA] Launching: ${title}\n════════════════════════════════════════════════════════════\n`);

    const options = {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' }
    };
    if (payload) {
      options.body = JSON.stringify(payload);
    }

    fetch(endpoint, options)
      .then(response => {
        if (!response.ok) {
          response.json().then(data => {
            window.appendTerminalOutput(`\n[ERROR] ${data.error || 'Ejecución fallida.'}\n`, true);
          }).catch(() => {
            window.appendTerminalOutput(`\n[ERROR] Código de respuesta: ${response.status}\n`, true);
          });
          return;
        }

        const reader = response.body.getReader();
        const decoder = new TextDecoder();
        let buffer = '';

        function processMessage(block) {
          const lines = block.split('\n');
          for (let line of lines) {
            line = line.trim();
            if (line.startsWith('data: ')) {
              const jsonStr = line.slice(6).trim();
              if (jsonStr === '[DONE]') {
                window.appendTerminalOutput(`\n[SYSTEM] Execution finished.\n`);
              } else {
                try {
                  const parsed = JSON.parse(jsonStr);
                  if (parsed.output !== undefined) {
                    window.appendTerminalOutput(parsed.output);
                  }
                } catch (e) {
                  window.appendTerminalOutput(jsonStr + '\n');
                }
              }
            }
          }
        }

        function readChunk() {
          reader.read().then(({ done, value }) => {
            if (done) {
              if (buffer.trim()) processMessage(buffer);
              window.appendTerminalOutput(`\n[SYSTEM] Stream completed.\n`);
              fetchSystemInfo();
              fetchTools();
              return;
            }
            buffer += decoder.decode(value, { stream: true });
            const parts = buffer.split('\n\n');
            buffer = parts.pop();
            parts.forEach(part => {
              if (part.trim()) processMessage(part);
            });
            readChunk();
          });
        }

        readChunk();
      })
      .catch(err => {
        window.appendTerminalOutput(`\n[ERROR] Failed to execute request: ${err}\n`, true);
      });
  };

  window.runTool = function(toolId, title) {
    window.runStreamAPI(`/api/tools/${toolId}/run`, `RUN ${title}`, {});
  };

  window.installTool = function(toolId, title) {
    window.runStreamAPI(`/api/tools/${toolId}/install`, `INSTALL ${title}`, {});
  };

  window.updateTool = function(toolId, title) {
    window.runStreamAPI(`/api/tools/${toolId}/update`, `UPDATE ${title}`, {});
  };

  // Execute terminal input command
  function executeCustomCommand() {
    const cmd = elTerminalInput.value.trim();
    if (!cmd) return;
    elTerminalInput.value = '';

    window.runStreamAPI('/api/exec', `EXEC ${cmd}`, { command: cmd });
  }

  // ── AI Copilot 5 Personas Integration ──────────────────────────────────────
  const elAiDrawer = document.getElementById('aiDrawer');
  const elBtnToggleAIChat = document.getElementById('btnToggleAIChat');
  const elBtnCloseAI = document.getElementById('btnCloseAI');
  const elAiChatOutput = document.getElementById('aiChatOutput');
  const elAiInput = document.getElementById('aiInput');
  const elBtnSendAI = document.getElementById('btnSendAI');
  const elPersonaSelectorTabs = document.getElementById('personaSelectorTabs');
  const elApBadge = document.getElementById('apBadge');
  const elApTask = document.getElementById('apTask');

  state.personas = [];
  state.selectedPersonaId = 'takizawa';

  async function fetchPersonas() {
    try {
      const res = await fetch('/api/ai/personas');
      const data = await res.json();
      state.personas = data;
      renderPersonaTabs();
    } catch (err) {
      console.error('Error fetching personas:', err);
    }
  }

  function renderPersonaTabs() {
    if (!elPersonaSelectorTabs || !state.personas.length) return;

    let html = '';
    state.personas.forEach(p => {
      const isActive = state.selectedPersonaId === p.id;
      html += `
        <div class="persona-tab ${isActive ? 'active' : ''}" data-id="${p.id}" style="color: ${isActive ? p.color : ''};">
          <i class="${p.icon}"></i>
          <span>${p.name}</span>
        </div>
      `;
    });
    elPersonaSelectorTabs.innerHTML = html;

    // Attach click event
    elPersonaSelectorTabs.querySelectorAll('.persona-tab').forEach(tab => {
      tab.addEventListener('click', () => {
        state.selectedPersonaId = tab.dataset.id;
        renderPersonaTabs();
        updateActivePersonaBanner();
      });
    });

    updateActivePersonaBanner();
  }

  function updateActivePersonaBanner() {
    const current = state.personas.find(p => p.id === state.selectedPersonaId);
    if (!current) return;

    if (elApBadge) {
      elApBadge.style.borderColor = current.color;
      elApBadge.style.color = current.color;
      elApBadge.innerHTML = `<i class="${current.icon}"></i> ${current.name.toUpperCase()}`;
    }
    if (elApTask) {
      elApTask.textContent = `${current.title} — ${current.task}`;
    }
  }

  function toggleAIDrawer() {
    if (elAiDrawer) {
      elAiDrawer.classList.toggle('collapsed');
      if (!elAiDrawer.classList.contains('collapsed')) {
        if (!state.personas.length) fetchPersonas();
        elAiInput.focus();
      }
    }
  }

  async function sendAIMessage() {
    const text = elAiInput.value.trim();
    if (!text) return;

    elAiInput.value = '';
    const activePersona = state.personas.find(p => p.id === state.selectedPersonaId) || {
      name: 'Takizawa',
      icon: 'fa-solid fa-user-ninja',
      color: '#ff007f',
      title: 'Comandante'
    };
    
    // Append User Message
    elAiChatOutput.innerHTML += `
      <div class="ai-msg user">
        <div class="msg-author" style="color: #fff;"><i class="fa-solid fa-user"></i> Tú</div>
        <div class="msg-content">${text}</div>
      </div>
    `;
    elAiChatOutput.scrollTop = elAiChatOutput.scrollHeight;

    // Loading indicator
    const loadingId = 'ai_loading_' + Date.now();
    elAiChatOutput.innerHTML += `
      <div class="ai-msg bot" id="${loadingId}" style="border-left: 3px solid ${activePersona.color};">
        <div class="msg-author" style="color: ${activePersona.color};">
          <i class="${activePersona.icon}"></i> ${activePersona.name} (${activePersona.title})
        </div>
        <div class="msg-content">
          <i class="fa-solid fa-spinner fa-spin"></i> Analizando misión y procesando consulta...
        </div>
      </div>
    `;
    elAiChatOutput.scrollTop = elAiChatOutput.scrollHeight;

    try {
      const res = await fetch('/api/ai/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          prompt: text,
          persona_id: state.selectedPersonaId,
          context: `Category: ${state.selectedCategory || 'All'}`
        })
      });
      const data = await res.json();
      
      const pResp = data.persona || activePersona;
      const loadEl = document.getElementById(loadingId);
      const sugCmd = data.suggested_command || "";

      if (loadEl) {
        loadEl.style.borderLeft = `3px solid ${pResp.color || activePersona.color}`;

        let actionBtnHtml = "";
        if (sugCmd) {
          // Escape quotes for inline click
          const safeCmd = sugCmd.replace(/"/g, '&quot;').replace(/'/g, "\\'");
          actionBtnHtml = `
            <div style="margin-top: 0.5rem;">
              <button class="btn btn-primary" onclick="quickExecuteCommand('${safeCmd}')" style="background: linear-gradient(135deg, ${pResp.color || '#ff007f'}, #00f3ff); color: #fff; font-size: 0.75rem; width: 100%;">
                <i class="fa-solid fa-bolt-lightning"></i> EJECUTAR TÁCTICA EN TERMINAL
              </button>
            </div>
          `;
        }

        loadEl.innerHTML = `
          <div class="msg-author" style="color: ${pResp.color || activePersona.color};">
            <i class="${pResp.icon || activePersona.icon}"></i> ${pResp.name} (${pResp.title})
          </div>
          <div class="msg-content">${data.reply}</div>
          ${actionBtnHtml}
          <span class="ai-source"><i class="fa-solid fa-microchip"></i> ${data.source || 'Escuadrón AI Agresivo'}</span>
        `;
      }
    } catch (err) {
      const loadEl = document.getElementById(loadingId);
      if (loadEl) {
        loadEl.innerHTML = `
          <div class="msg-author" style="color: var(--color-red);"><i class="fa-solid fa-triangle-exclamation"></i> Error</div>
          <div class="msg-content" style="color: var(--color-red);">Error de comunicación con el especialista de IA.</div>
        `;
      }
    }
    elAiChatOutput.scrollTop = elAiChatOutput.scrollHeight;
  }

  // Quick Command Executor Helper
  window.quickExecuteCommand = function(cmd) {
    if (!cmd) return;
    elTerminalInput.value = cmd;
    executeCustomCommand();
  };

  if (elBtnToggleAIChat) elBtnToggleAIChat.addEventListener('click', toggleAIDrawer);
  if (elBtnCloseAI) elBtnCloseAI.addEventListener('click', toggleAIDrawer);
  if (elBtnSendAI) elBtnSendAI.addEventListener('click', sendAIMessage);
  if (elAiInput) {
    elAiInput.addEventListener('keydown', (e) => {
      if (e.key === 'Enter') sendAIMessage();
    });
  }

  // ── Event Listeners ───────────────────────────────────────────────────────────
  elSearchInput.addEventListener('input', (e) => {
    state.searchQuery = e.target.value.trim();
    fetchTools();
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === '/' && document.activeElement !== elSearchInput && document.activeElement !== elTerminalInput && document.activeElement !== elAiInput) {
      e.preventDefault();
      elSearchInput.focus();
    }
  });

  elStatusFilters.querySelectorAll('.pill').forEach(btn => {
    btn.addEventListener('click', () => {
      elStatusFilters.querySelectorAll('.pill').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      state.selectedStatus = btn.dataset.status;
      fetchTools();
    });
  });

  elBtnRefresh.addEventListener('click', () => {
    fetchSystemInfo();
    fetchCategories();
    fetchTools();
  });

  elBtnRunTerminalInput.addEventListener('click', executeCustomCommand);
  elTerminalInput.addEventListener('keydown', (e) => {
    if (e.key === 'Enter') executeCustomCommand();
  });

  elBtnClearTerminal.addEventListener('click', () => {
    elTerminalOutput.innerHTML = '[SYSTEM] Terminal logs cleared.\n';
  });

  elBtnToggleTerminal.addEventListener('click', () => {
    state.isTerminalCollapsed = !state.isTerminalCollapsed;
    if (state.isTerminalCollapsed) {
      elTerminalDrawer.classList.add('collapsed');
      elToggleTerminalIcon.className = 'fa-solid fa-chevron-up';
    } else {
      elTerminalDrawer.classList.remove('collapsed');
      elToggleTerminalIcon.className = 'fa-solid fa-chevron-down';
    }
  });

  // ── Agency War Room Integration ─────────────────────────────────────────────
  const elWarroomModal = document.getElementById('warroomModal');
  const elBtnAgencyWarRoom = document.getElementById('btnAgencyWarRoom');
  const elBtnCloseWarRoom = document.getElementById('btnCloseWarRoom');
  const elBtnLaunchWarRoom = document.getElementById('btnLaunchWarRoom');
  const elWarroomTargetInput = document.getElementById('warroomTargetInput');
  const elWarroomMissionInput = document.getElementById('warroomMissionInput');
  const elWarroomOutput = document.getElementById('warroomOutput');

  function toggleWarRoomModal() {
    if (elWarroomModal) {
      elWarroomModal.classList.toggle('hidden');
    }
  }

  async function launchAgencyMission() {
    const target = elWarroomTargetInput.value.trim() || '127.0.0.1';
    const mission = elWarroomMissionInput.value.trim() || 'Pentesting e Informe de Agencia';

    elWarroomOutput.innerHTML = `
      <div style="text-align: center; padding: 2rem; color: var(--color-cyan);">
        <i class="fa-solid fa-spinner fa-spin" style="font-size: 2.5rem; margin-bottom: 1rem;"></i>
        <p><strong>DESPLEGANDO AGENCIA PANDORA EN GUERRA...</strong></p>
        <p style="font-size: 0.8rem; color: var(--text-muted);">Coordinando a Takizawa, Ghost, Aegis, Cipher y Spectre en paralelo...</p>
      </div>
    `;

    try {
      const res = await fetch('/api/ai/agency-briefing', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ target, mission })
      });
      const data = await res.json();

      let html = `
        <div style="background: rgba(255,0,127,0.1); border: 1px solid var(--color-magenta); padding: 0.85rem; border-radius: var(--radius-sm); font-size: 0.8rem;">
          <strong style="color: var(--color-magenta);"><i class="fa-solid fa-building-shield"></i> INFORMACIÓN EJECUTIVA DE AGENCIA:</strong> ${data.mission}<br>
          <span style="color: var(--text-muted); font-family: var(--font-mono);">Objetivo Principal: <strong>${data.target}</strong> | Auditado: ${data.timestamp}</span>
        </div>
      `;

      data.agents.forEach(ag => {
        const p = ag.persona;
        const safeCmd = ag.command.replace(/"/g, '&quot;').replace(/'/g, "\\'");
        html += `
          <div class="agent-brief-card" style="border-left: 4px solid ${p.color};">
            <div class="agent-brief-header">
              <div class="agent-brief-name" style="color: ${p.color};">
                <i class="${p.icon}"></i> ${p.name} — ${p.title}
              </div>
              <span class="agent-brief-status" style="color: ${p.color}; border: 1px solid ${p.color};">${ag.status}</span>
            </div>
            <div class="agent-brief-text">${ag.briefing}</div>
            <div style="background: #050609; padding: 0.5rem; border-radius: 4px; font-family: var(--font-mono); font-size: 0.75rem; color: var(--color-cyan);">
              <code>${ag.command}</code>
            </div>
            <div>
              <button class="btn btn-primary" onclick="quickExecuteCommand('${safeCmd}'); toggleWarRoomModal();" style="background: ${p.color}; color: #fff; font-size: 0.75rem; padding: 0.35rem 0.75rem;">
                <i class="fa-solid fa-play"></i> Ejecutar Táctica de ${p.name}
              </button>
            </div>
          </div>
        `;
      });

      elWarroomOutput.innerHTML = html;
    } catch (err) {
      elWarroomOutput.innerHTML = `<div style="color: var(--color-red); padding: 2rem; text-align: center;">Error al conectar con la Agencia de IA.</div>`;
    }
  }

  if (elBtnAgencyWarRoom) elBtnAgencyWarRoom.addEventListener('click', toggleWarRoomModal);
  if (elBtnCloseWarRoom) elBtnCloseWarRoom.addEventListener('click', toggleWarRoomModal);
  if (elBtnLaunchWarRoom) elBtnLaunchWarRoom.addEventListener('click', launchAgencyMission);

  // ── DEDICATED TOOL PAGE SPA CONTROLLER ────────────────────────────────────────
  const elDashboardGridView = document.getElementById('dashboardGridView');
  const elToolPageView = document.getElementById('toolPageView');
  const elBtnBackToDashboard = document.getElementById('btnBackToDashboard');
  const elToolPageBreadcrumb = document.getElementById('toolPageBreadcrumb');

  const elTpBadgeStatus = document.getElementById('tpBadgeStatus');
  const elTpCategoryBadge = document.getElementById('tpCategoryBadge');
  const elTpTitle = document.getElementById('tpTitle');
  const elTpDesc = document.getElementById('tpDesc');

  const elTpMenuActionRun = document.getElementById('tpMenuActionRun');
  const elTpMenuActionInstall = document.getElementById('tpMenuActionInstall');
  const elTpMenuActionUpdate = document.getElementById('tpMenuActionUpdate');
  const elTpMenuActionProject = document.getElementById('tpMenuActionProject');

  const elTpTargetInput = document.getElementById('tpTargetInput');
  const elTpCustomFlagsInput = document.getElementById('tpCustomFlagsInput');
  const elTpCmdPreviewText = document.getElementById('tpCmdPreviewText');
  const elTpBtnExecute = document.getElementById('tpBtnExecute');
  const elTpBtnCopyCmd = document.getElementById('tpBtnCopyCmd');
  const elTpTerminalOutput = document.getElementById('tpTerminalOutput');
  const elTpExecStatusText = document.getElementById('tpExecStatusText');

  let currentToolPageData = null;
  let activePreset = 'default';

  window.openToolPage = function(toolId) {
    fetch(`/api/tools/${toolId}`)
      .then(res => res.json())
      .then(tool => {
        currentToolPageData = tool;
        window.location.hash = `tool/${toolId}`;

        // Switch SPA View
        elDashboardGridView.classList.add('hidden');
        elToolPageView.classList.remove('hidden');
        window.scrollTo({ top: 0, behavior: 'smooth' });

        // Update Header & Breadcrumb
        elToolPageBreadcrumb.innerHTML = `<span style="color: var(--text-muted);">${tool.category}</span> / <strong style="color: var(--color-cyan);">${tool.title}</strong>`;
        elTpTitle.textContent = tool.title;
        elTpDesc.textContent = tool.description;
        elTpCategoryBadge.textContent = tool.category;

        const isInst = tool.is_installed;
        elTpBadgeStatus.className = `badge-status ${isInst ? 'installed' : 'pending'}`;
        elTpBadgeStatus.textContent = isInst ? 'INSTALADO' : 'PENDIENTE';

        // Setup Actions Menu
        if (tool.project_url) {
          elTpMenuActionProject.style.display = 'flex';
          elTpMenuActionProject.onclick = () => window.open(tool.project_url, '_blank');
        } else {
          elTpMenuActionProject.style.display = 'none';
        }

        elTpMenuActionRun.onclick = () => {
          document.querySelector('.tool-page-workspace').scrollIntoView({ behavior: 'smooth' });
        };
        elTpMenuActionInstall.onclick = () => window.installTool(tool.id, tool.title);
        elTpMenuActionUpdate.onclick = () => window.updateTool(tool.id, tool.title);

        updateCmdPreview();
      })
      .catch(err => {
        console.error('Error al cargar datos de herramienta:', err);
      });
  };

  function showDashboardGrid() {
    window.location.hash = '';
    elToolPageView.classList.add('hidden');
    elDashboardGridView.classList.remove('hidden');
  }

  if (elBtnBackToDashboard) {
    elBtnBackToDashboard.addEventListener('click', showDashboardGrid);
  }

  // Presets & Form Listeners
  document.querySelectorAll('.preset-chips-row .pill').forEach(btn => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.preset-chips-row .pill').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      activePreset = btn.dataset.preset;
      updateCmdPreview();
    });
  });

  function updateCmdPreview() {
    if (!currentToolPageData) return;
    const baseCmd = (currentToolPageData.run_commands && currentToolPageData.run_commands.length > 0)
      ? currentToolPageData.run_commands[0]
      : (currentToolPageData.install_commands ? currentToolPageData.install_commands[0] : 'echo "No command"');

    const target = elTpTargetInput ? elTpTargetInput.value.trim() : '';
    const customFlags = elTpCustomFlagsInput ? elTpCustomFlagsInput.value.trim() : '';

    let presetFlags = '';
    if (activePreset === 'aggressive') {
      presetFlags = '-A -T4 --script=default,vuln';
    } else if (activePreset === 'stealth') {
      presetFlags = '-sS -T2 --randomize-hosts';
    }

    let finalCmd = baseCmd;
    if (target) finalCmd += ` ${target}`;
    if (presetFlags) finalCmd += ` ${presetFlags}`;
    if (customFlags) finalCmd += ` ${customFlags}`;

    if (elTpCmdPreviewText) {
      elTpCmdPreviewText.textContent = finalCmd;
    }
    return { baseCmd, customArgs: `${target} ${presetFlags} ${customFlags}`.trim() };
  }

  if (elTpTargetInput) elTpTargetInput.addEventListener('input', updateCmdPreview);
  if (elTpCustomFlagsInput) elTpCustomFlagsInput.addEventListener('input', updateCmdPreview);

  if (elTpBtnCopyCmd) {
    elTpBtnCopyCmd.addEventListener('click', () => {
      const text = elTpCmdPreviewText.textContent;
      navigator.clipboard.writeText(text);
      elTpBtnCopyCmd.innerHTML = `<i class="fa-solid fa-check"></i> ¡Copiado!`;
      setTimeout(() => {
        elTpBtnCopyCmd.innerHTML = `<i class="fa-solid fa-copy"></i> Copiar Comando`;
      }, 2000);
    });
  }

  if (elTpBtnExecute) {
    elTpBtnExecute.addEventListener('click', () => {
      if (!currentToolPageData) return;
      const { customArgs } = updateCmdPreview();
      
      elTpExecStatusText.textContent = 'EJECUTANDO...';
      elTpExecStatusText.style.color = 'var(--color-magenta)';
      elTpTerminalOutput.innerHTML = `\n[PANDORA] Iniciando página de herramienta: ${currentToolPageData.title}\n`;

      fetch(`/api/tools/${currentToolPageData.id}/run`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ args: customArgs })
      })
      .then(response => {
        const reader = response.body.getReader();
        const decoder = new TextDecoder();
        let buffer = '';

        function readChunk() {
          reader.read().then(({ done, value }) => {
            if (done) {
              elTpExecStatusText.textContent = 'FINALIZADO';
              elTpExecStatusText.style.color = 'var(--color-green)';
              elTpTerminalOutput.innerHTML += `\n[SYSTEM] Proceso completado con éxito.\n`;
              return;
            }
            buffer += decoder.decode(value, { stream: true });
            const parts = buffer.split('\n\n');
            buffer = parts.pop();
            parts.forEach(part => {
              const lines = part.split('\n');
              lines.forEach(line => {
                if (line.trim().startsWith('data: ')) {
                  const jsonStr = line.replace('data: ', '').trim();
                  try {
                    const parsed = JSON.parse(jsonStr);
                    if (parsed.output !== undefined) {
                      elTpTerminalOutput.innerHTML += parsed.output;
                      elTpTerminalOutput.scrollTop = elTpTerminalOutput.scrollHeight;
                    }
                  } catch (e) {}
                }
              });
            });
            readChunk();
          });
        }
        readChunk();
      });
    });
  }

  // Hash-based Router
  function handleHashChange() {
    const hash = window.location.hash;
    if (hash.startsWith('#tool/')) {
      const toolId = hash.replace('#tool/', '');
      openToolPage(toolId);
    } else {
      showDashboardGrid();
    }
  }

  window.addEventListener('hashchange', handleHashChange);

  // ── Initial Load ──────────────────────────────────────────────────────────────
  fetchSystemInfo();
  fetchCategories();
  fetchTools();
  fetchPersonas();
  handleHashChange();
});
