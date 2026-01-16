/**
 * Application Todo - JavaScript
 * INF563 - Test Logiciel
 * 
 * Fonctionnalités:
 * - Ajouter des tâches
 * - Marquer comme complétées
 * - Supprimer des tâches
 * - Filtrer les tâches
 * - Persistance avec localStorage
 */

class TodoApp {
    constructor() {
        this.tasks = [];
        this.currentFilter = 'all';
        this.storageKey = 'todoApp_tasks';
        
        // Éléments DOM
        this.form = document.getElementById('todo-form');
        this.input = document.getElementById('task-input');
        this.taskList = document.getElementById('task-list');
        this.emptyMessage = document.getElementById('empty-message');
        this.filterButtons = document.querySelectorAll('.filter-btn');
        this.totalCount = document.getElementById('total-count');
        this.pendingCount = document.getElementById('pending-count');
        this.completedCount = document.getElementById('completed-count');
        this.clearCompletedBtn = document.getElementById('clear-completed');
        this.clearAllBtn = document.getElementById('clear-all');
        
        this.init();
    }
    
    init() {
        // Charger les tâches sauvegardées
        this.loadTasks();
        
        // Event listeners
        this.form.addEventListener('submit', (e) => this.handleSubmit(e));
        this.filterButtons.forEach(btn => {
            btn.addEventListener('click', () => this.setFilter(btn.dataset.filter));
        });
        this.clearCompletedBtn.addEventListener('click', () => this.clearCompleted());
        this.clearAllBtn.addEventListener('click', () => this.clearAll());
        
        // Rendu initial
        this.render();
    }
    
    // Charger les tâches depuis localStorage
    loadTasks() {
        try {
            const saved = localStorage.getItem(this.storageKey);
            this.tasks = saved ? JSON.parse(saved) : [];
        } catch (e) {
            console.error('Erreur lors du chargement des tâches:', e);
            this.tasks = [];
        }
    }
    
    // Sauvegarder les tâches dans localStorage
    saveTasks() {
        try {
            localStorage.setItem(this.storageKey, JSON.stringify(this.tasks));
        } catch (e) {
            console.error('Erreur lors de la sauvegarde des tâches:', e);
        }
    }
    
    // Gérer la soumission du formulaire
    handleSubmit(e) {
        e.preventDefault();
        const text = this.input.value.trim();
        
        if (text) {
            this.addTask(text);
            this.input.value = '';
            this.input.focus();
        }
    }
    
    // Ajouter une nouvelle tâche
    addTask(text) {
        const task = {
            id: Date.now().toString(),
            text: text,
            completed: false,
            createdAt: new Date().toISOString()
        };
        
        this.tasks.unshift(task);
        this.saveTasks();
        this.render();
    }
    
    // Basculer l'état d'une tâche
    toggleTask(id) {
        const task = this.tasks.find(t => t.id === id);
        if (task) {
            task.completed = !task.completed;
            this.saveTasks();
            this.render();
        }
    }
    
    // Supprimer une tâche
    deleteTask(id) {
        this.tasks = this.tasks.filter(t => t.id !== id);
        this.saveTasks();
        this.render();
    }
    
    // Définir le filtre actif
    setFilter(filter) {
        this.currentFilter = filter;
        this.filterButtons.forEach(btn => {
            btn.classList.toggle('active', btn.dataset.filter === filter);
        });
        this.render();
    }
    
    // Supprimer les tâches terminées
    clearCompleted() {
        this.tasks = this.tasks.filter(t => !t.completed);
        this.saveTasks();
        this.render();
    }
    
    // Supprimer toutes les tâches
    clearAll() {
        if (confirm('Êtes-vous sûr de vouloir supprimer toutes les tâches ?')) {
            this.tasks = [];
            this.saveTasks();
            this.render();
        }
    }
    
    // Obtenir les tâches filtrées
    getFilteredTasks() {
        switch (this.currentFilter) {
            case 'pending':
                return this.tasks.filter(t => !t.completed);
            case 'completed':
                return this.tasks.filter(t => t.completed);
            default:
                return this.tasks;
        }
    }
    
    // Mettre à jour les statistiques
    updateStats() {
        const total = this.tasks.length;
        const completed = this.tasks.filter(t => t.completed).length;
        const pending = total - completed;
        
        this.totalCount.textContent = total;
        this.pendingCount.textContent = pending;
        this.completedCount.textContent = completed;
    }
    
    // Créer l'élément HTML d'une tâche
    createTaskElement(task) {
        const li = document.createElement('li');
        li.className = `task-item ${task.completed ? 'completed' : ''}`;
        li.dataset.id = task.id;
        
        li.innerHTML = `
            <div class="task-checkbox ${task.completed ? 'checked' : ''}" 
                 role="checkbox" 
                 aria-checked="${task.completed}"
                 tabindex="0"></div>
            <span class="task-text">${this.escapeHtml(task.text)}</span>
            <button class="delete-btn" aria-label="Supprimer la tâche" title="Supprimer">×</button>
        `;
        
        // Event listeners
        const checkbox = li.querySelector('.task-checkbox');
        const deleteBtn = li.querySelector('.delete-btn');
        
        checkbox.addEventListener('click', () => this.toggleTask(task.id));
        checkbox.addEventListener('keypress', (e) => {
            if (e.key === 'Enter' || e.key === ' ') {
                this.toggleTask(task.id);
            }
        });
        deleteBtn.addEventListener('click', () => this.deleteTask(task.id));
        
        return li;
    }
    
    // Échapper le HTML pour éviter les injections XSS
    escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }
    
    // Rendu de la liste des tâches
    render() {
        const filteredTasks = this.getFilteredTasks();
        
        // Vider la liste
        this.taskList.innerHTML = '';
        
        // Afficher les tâches
        filteredTasks.forEach(task => {
            this.taskList.appendChild(this.createTaskElement(task));
        });
        
        // Afficher/masquer le message vide
        if (filteredTasks.length === 0) {
            this.emptyMessage.classList.remove('hidden');
        } else {
            this.emptyMessage.classList.add('hidden');
        }
        
        // Mettre à jour les stats
        this.updateStats();
    }
}

// Initialiser l'application au chargement de la page
document.addEventListener('DOMContentLoaded', () => {
    window.todoApp = new TodoApp();
});
