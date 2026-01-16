# Projet 2 - Tests E2E Todo App avec Selenium

## 📋 Description

Ce projet contient une **application Todo web** et ses **tests End-to-End (E2E) automatisés** avec Selenium WebDriver en Python. L'application permet de gérer une liste de tâches avec persistence des données via localStorage.

Ce projet fait partie du cours **INF563 - Test Logiciel**.

## 🎯 Objectifs Pédagogiques

- Configuration et utilisation de Selenium WebDriver
- Écriture de tests E2E automatisés
- Manipulation du DOM avec Selenium
- Tests de persistence des données
- Patterns de test (Page Object Model, assertions)

## 📁 Structure du Projet

```
projet2-todo-e2e/
├── todo_app/
│   ├── index.html          # Interface utilisateur HTML
│   ├── style.css           # Styles et mise en page
│   └── script.js           # Logique JavaScript
├── tests/
│   └── test_todo_e2e.py    # Tests Selenium automatisés
├── requirements.txt        # Dépendances Python
└── README.md
```

## ✨ Fonctionnalités de l'Application

| Fonctionnalité | Description |
|----------------|-------------|
| ➕ **Ajout de tâches** | Zone de saisie pour créer de nouvelles tâches |
| 💾 **Persistence** | Sauvegarde automatique dans localStorage |
| 📋 **Liste dynamique** | Affichage temps réel des tâches |
| ✅ **Complétion** | Marquer/démarquer les tâches comme terminées |
| 🗑️ **Suppression** | Supprimer des tâches individuelles |
| 🔍 **Filtres** | Afficher Toutes / En cours / Terminées |
| 📊 **Statistiques** | Compteur en temps réel des tâches |

## 🔧 Prérequis

- **Python** 3.8+
- **Google Chrome** (dernière version)
- **ChromeDriver** (compatible avec votre version de Chrome)

### Vérifier la version de Chrome
```bash
# Windows
reg query "HKEY_CURRENT_USER\Software\Google\Chrome\BLBeacon" /v version

# Télécharger ChromeDriver correspondant sur:
# https://chromedriver.chromium.org/downloads
```

## 📦 Installation

1. **Cloner le projet**
```bash
git clone https://github.com/godzilla21vs/projet2-todo-e2e.git
cd projet2-todo-e2e
```

2. **Créer un environnement virtuel** (recommandé)
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

## 🚀 Exécution

### Ouvrir l'application Todo
```
Ouvrez todo_app/index.html dans un navigateur web
```

### Lancer les tests E2E

```bash
# Avec unittest (verbeux)
python -m unittest tests/test_todo_e2e.py -v

# Avec pytest (recommandé)
pytest tests/test_todo_e2e.py -v

# Générer un rapport HTML (nécessite pytest-html)
pytest tests/test_todo_e2e.py --html=report.html
```

## 📝 Scénarios de Test

### Tests Fonctionnels

| ID | Scénario | Type | Description |
|----|----------|------|-------------|
| TC-E2E-001 | Ajouter une tâche | Fonctionnel | Vérifie l'ajout d'une nouvelle tâche |
| TC-E2E-002 | Ajouter plusieurs tâches | Fonctionnel | Vérifie l'ajout de multiples tâches |
| TC-E2E-003 | Empêcher tâche vide | Validation | Vérifie le rejet des tâches vides |
| TC-E2E-004 | Marquer comme complétée | Fonctionnel | Vérifie le marquage d'une tâche |
| TC-E2E-005 | Basculer l'état | Fonctionnel | Vérifie le toggle du statut |
| TC-E2E-006 | Supprimer une tâche | Fonctionnel | Vérifie la suppression |

### Tests de Filtrage

| ID | Scénario | Type | Description |
|----|----------|------|-------------|
| TC-E2E-007 | Filtrer tâches en cours | Fonctionnel | Affiche uniquement les incomplètes |
| TC-E2E-008 | Filtrer tâches terminées | Fonctionnel | Affiche uniquement les complètes |
| TC-E2E-009 | Afficher toutes | Fonctionnel | Affiche toutes les tâches |

### Tests de Persistence

| ID | Scénario | Type | Description |
|----|----------|------|-------------|
| TC-E2E-010 | Persistence après reload | Non-fonctionnel | Données conservées après F5 |
| TC-E2E-011 | Persistence état complété | Non-fonctionnel | États conservés après reload |
| TC-E2E-012 | Supprimer tâches terminées | Fonctionnel | Suppression en masse |

## 🔬 Architecture des Tests

```python
# Exemple de structure d'un test
class TodoE2ETest(unittest.TestCase):
    
    @classmethod
    def setUpClass(cls):
        # Initialisation du WebDriver
        cls.driver = webdriver.Chrome()
        
    def test_add_task(self):
        # Arrange
        task_text = "Nouvelle tâche"
        
        # Act
        input_field = self.driver.find_element(By.ID, "task-input")
        input_field.send_keys(task_text)
        add_button = self.driver.find_element(By.ID, "add-btn")
        add_button.click()
        
        # Assert
        task_list = self.driver.find_element(By.ID, "task-list")
        self.assertIn(task_text, task_list.text)
```

## 📊 Couverture des Tests

```
Total des tests : 12
├── Tests Fonctionnels : 10 (83%)
├── Tests de Validation : 1 (8%)
└── Tests Non-fonctionnels : 2 (17%)

Fonctionnalités couvertes :
├── Ajout de tâches ✓
├── Complétion ✓
├── Suppression ✓
├── Filtrage ✓
├── Persistence ✓
└── Validation ✓
```

## 🖥️ Environnement de Test

| Élément | Spécification |
|---------|---------------|
| **Navigateur** | Google Chrome (dernière version) |
| **WebDriver** | ChromeDriver |
| **Framework** | unittest / pytest |
| **Langage** | Python 3.8+ |

## 🔗 Dépendances

```
selenium>=4.0.0
webdriver-manager>=3.8.0
pytest>=7.0.0
pytest-html>=3.0.0
```

## 👤 Auteur

**Cours INF563 - Test Logiciel**

---

*Ce projet démontre les bonnes pratiques en tests End-to-End avec Selenium WebDriver.*
