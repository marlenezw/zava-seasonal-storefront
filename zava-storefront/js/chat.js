/**
 * Zava Season Agent Chat Widget
 * Allows users to request seasonal changes via chat interface
 */

class ZavaChatWidget {
    constructor() {
        this.panel = document.getElementById('chat-panel');
        this.toggle = document.getElementById('chat-toggle');
        this.close = document.getElementById('chat-close');
        this.messages = document.getElementById('chat-messages');
        this.input = document.getElementById('chat-input');
        this.sendBtn = document.getElementById('chat-send');
        this.status = document.getElementById('chat-status');
        this.clearBtn = document.getElementById('chat-clear');
        
        this.isProcessing = false;
        this.serverUrl = this.detectServerUrl();
        this.storageKey = 'zava-chat-history';
        
        this.init();
    }
    
    detectServerUrl() {
        const hostname = window.location.hostname;
        
        // GitHub Pages - use Azure Container App backend
        if (hostname.includes('github.io')) {
            return 'https://zava-api.kindmushroom-3594608e.westus2.azurecontainerapps.io';
        }
        
        // GitHub Codespaces - forward port 5001
        if (hostname.includes('.app.github.dev')) {
            // Convert storefront URL to API server URL
            // e.g., xxx-3000.app.github.dev -> xxx-5001.app.github.dev
            return window.location.origin.replace('-3000.', '-5001.');
        }
        
        // Azure Container Apps - same origin
        if (hostname.includes('.azurecontainerapps.io')) {
            return window.location.origin;
        }
        
        // Custom deployed backend (set via window config)
        if (window.ZAVA_API_URL) {
            return window.ZAVA_API_URL;
        }
        
        // Default: local development
        return 'http://localhost:5001';
    }
    
    init() {
        // Toggle panel
        this.toggle.addEventListener('click', () => this.togglePanel());
        this.close.addEventListener('click', () => this.togglePanel(false));
        
        // Send message
        this.sendBtn.addEventListener('click', () => this.sendMessage());
        this.input.addEventListener('keypress', (e) => {
            if (e.key === 'Enter' && !this.isProcessing) {
                this.sendMessage();
            }
        });
        
        // Clear history
        if (this.clearBtn) {
            this.clearBtn.addEventListener('click', () => this.clearHistory());
        }
        
        // Restore history
        this.restoreHistory();
    }
    
    togglePanel(show = null) {
        if (show === null) {
            this.panel.classList.toggle('hidden');
        } else if (show) {
            this.panel.classList.remove('hidden');
        } else {
            this.panel.classList.add('hidden');
        }
    }
    
    saveHistory() {
        // Save only the text content, not HTML to prevent XSS
        const messages = Array.from(this.messages.children).map(msg => {
            return {
                type: msg.classList.contains('user') ? 'user' : 'bot',
                text: msg.textContent
            };
        });
        localStorage.setItem(this.storageKey, JSON.stringify(messages));
    }
    
    restoreHistory() {
        try {
            const historyJson = localStorage.getItem(this.storageKey);
            if (historyJson) {
                const messages = JSON.parse(historyJson);
                this.messages.innerHTML = ''; // Clear existing
                messages.forEach(msg => {
                    this.addMessage(msg.text, msg.type);
                });
                this.messages.scrollTop = this.messages.scrollHeight;
            }
        } catch (e) {
            console.error('Failed to restore history:', e);
            // Clear corrupted history
            localStorage.removeItem(this.storageKey);
        }
    }
    
    clearHistory() {
        localStorage.removeItem(this.storageKey);
        this.messages.innerHTML = '';
        this.addMessage('Hi! Welcome to Zava Seasonal Storefront. Are you interested in seeing any of our other seasonal collections? Try Summer 2026 or Fall 2026.');
    }
    
    escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }
    
    addMessage(content, type = 'bot', isLog = false) {
        const message = document.createElement('div');
        message.className = `chat-message ${type}`;
        
        const contentDiv = document.createElement('div');
        contentDiv.className = 'message-content';
        
        // Always use textContent to prevent XSS, unless it's a trusted log entry
        if (isLog && type === 'bot') {
            // For agent logs, sanitize but allow basic formatting
            contentDiv.textContent = content;
        } else {
            contentDiv.textContent = content;
        }
        
        message.appendChild(contentDiv);
        this.messages.appendChild(message);
        this.messages.scrollTop = this.messages.scrollHeight;
        
        this.saveHistory();
        return contentDiv;
    }
    
    addAgentLog() {
        const message = document.createElement('div');
        message.className = 'chat-message bot';
        
        const contentDiv = document.createElement('div');
        contentDiv.className = 'message-content';
        
        const titleSpan = document.createElement('strong');
        titleSpan.textContent = '🤖 Agent Activity:';
        contentDiv.appendChild(titleSpan);
        
        const logDiv = document.createElement('div');
        logDiv.className = 'agent-log';
        logDiv.id = 'current-agent-log';
        
        contentDiv.appendChild(logDiv);
        message.appendChild(contentDiv);
        this.messages.appendChild(message);
        this.messages.scrollTop = this.messages.scrollHeight;
        
        return logDiv;
    }
    
    addLogEntry(text, type = 'step') {
        const logDiv = document.getElementById('current-agent-log');
        if (!logDiv) return;
        
        const icons = {
            skill: '🎯',
            tool: '🔧',
            step: '▶️',
            success: '✅',
            error: '❌',
            info: 'ℹ️'
        };
        
        const entry = document.createElement('div');
        entry.className = `log-entry ${type}`;
        
        const iconSpan = document.createElement('span');
        iconSpan.className = 'log-icon';
        iconSpan.textContent = icons[type] || '•';
        
        const textSpan = document.createElement('span');
        textSpan.className = 'log-text';
        textSpan.textContent = text;
        
        entry.appendChild(iconSpan);
        entry.appendChild(textSpan);
        
        logDiv.appendChild(entry);
        logDiv.scrollTop = logDiv.scrollHeight;
        this.messages.scrollTop = this.messages.scrollHeight;
        
        this.saveHistory();
    }
    
    setStatus(text, isRunning = false) {
        this.status.textContent = text;
        this.status.className = isRunning ? 'chat-status running' : 'chat-status';
    }
    
    async sendMessage() {
        const text = this.input.value.trim();
        if (!text || this.isProcessing) return;
        
        // Add user message
        this.addMessage(text, 'user');
        this.input.value = '';
        
        // Parse for season request
        const seasonMatch = this.parseSeasonRequest(text);
        
        if (!seasonMatch) {
            this.addMessage("I can help you change the storefront season! Try saying something like 'Switch to Summer 2026' or 'Update for Winter'.");
            return;
        }
        
        // Start processing
        this.isProcessing = true;
        this.sendBtn.disabled = true;
        this.setStatus('● Running agent...', true);
        
        // Add agent log container
        const logDiv = this.addAgentLog();
        
        try {
            // Call the backend API with fetch streaming
            const response = await fetch(`${this.serverUrl}/api/season`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ season: seasonMatch })
            });
            
            if (!response.ok) {
                throw new Error(`Server error: ${response.status}`);
            }
            
            // Read streaming response
            const reader = response.body.getReader();
            const decoder = new TextDecoder();
            let buffer = '';
            
            while (true) {
                const { done, value } = await reader.read();
                if (done) break;
                
                buffer += decoder.decode(value, { stream: true });
                const lines = buffer.split('\n');
                buffer = lines.pop() || ''; // Keep incomplete line in buffer
                
                for (const line of lines) {
                    if (line.startsWith('data: ')) {
                        try {
                            const data = JSON.parse(line.slice(6));
                            this.handleAgentEvent(data);
                        } catch (e) {
                            // Not JSON, skip
                        }
                    }
                }
            }
            
        } catch (error) {
            console.error('Chat error:', error);
            this.addLogEntry(`Error: ${error.message}`, 'error');
            this.addMessage(`Sorry, I encountered an error: ${error.message}. Make sure the backend server is running on port 5001.`);
            this.setStatus('● Ready');
        } finally {
            this.isProcessing = false;
            this.sendBtn.disabled = false;
        }
    }
    
    handleAgentEvent(data) {
        switch (data.type) {
            case 'skill':
                this.addLogEntry(`🎯 Skill: ${data.name}`, 'skill');
                if (data.message) {
                    this.addLogEntry(data.message, 'info');
                }
                break;
            case 'tool':
                this.addLogEntry(`🔧 Tool: ${data.name}`, 'tool');
                if (data.message) {
                    this.addLogEntry(data.message, 'info');
                }
                break;
            case 'step':
                this.addLogEntry(data.message, 'step');
                break;
            case 'success':
                this.addLogEntry(data.message, 'success');
                break;
            case 'error':
                this.addLogEntry(data.message, 'error');
                break;
            case 'complete':
                this.addLogEntry(data.message, 'success');
                this.saveHistory();
                // Show completion message and reload
                this.addMessage("✨ Done! The storefront has been updated. Refreshing in 3 seconds...");
                this.setStatus('● Complete!', false);
                setTimeout(() => {
                    window.location.reload();
                }, 3000);
                break;
            case 'info':
                if (data.message) {
                    this.addLogEntry(data.message, 'info');
                }
                break;
            default:
                if (data.message) {
                    this.addLogEntry(data.message, 'info');
                }
        }
    }
    
    parseSeasonRequest(text) {
        const lower = text.toLowerCase();
        
        // Common patterns
        const patterns = [
            /(?:switch|change|update|set)\s+(?:to|for)?\s*(winter|spring|summer|fall|autumn)\s*(\d{4})?/i,
            /(winter|spring|summer|fall|autumn)\s*(\d{4})?\s*(?:theme|season|collection)?/i,
            /(?:make it|go)\s*(winter|spring|summer|fall|autumn)/i,
        ];
        
        for (const pattern of patterns) {
            const match = text.match(pattern);
            if (match) {
                const season = match[1].charAt(0).toUpperCase() + match[1].slice(1).toLowerCase();
                const year = match[2] || '2026';
                return `${season} ${year}`;
            }
        }
        
        // Special occasions
        if (lower.includes('football') || lower.includes('game day')) {
            return 'Football Season';
        }
        if (lower.includes('valentine')) {
            return "Valentine's Day";
        }
        
        return null;
    }
}

// Initialize when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    window.zavaChat = new ZavaChatWidget();
});
