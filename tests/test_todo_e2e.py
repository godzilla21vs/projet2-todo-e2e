"""
Tests End-to-End (E2E) pour l'Application Todo
INF563 - Test Logiciel

Ce module contient les tests Selenium pour valider les fonctionnalités
de l'application Todo.

Scénarios testés:
- Ajouter une tâche
- Marquer une tâche comme complétée
- Supprimer une tâche
- Filtrer les tâches
- Persistence des données
"""

import unittest
import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options


class TodoE2ETest(unittest.TestCase):
    """Tests E2E pour l'application Todo."""
    
    @classmethod
    def setUpClass(cls):
        """Configuration initiale du WebDriver."""
        chrome_options = Options()
        chrome_options.add_argument("--headless")  # Mode sans interface
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--window-size=1920,1080")
        
        cls.driver = webdriver.Chrome(options=chrome_options)
        cls.driver.implicitly_wait(10)
        
        # Chemin vers l'application Todo
        current_dir = os.path.dirname(os.path.abspath(__file__))
        cls.app_path = os.path.join(current_dir, "..", "todo_app", "index.html")
        cls.app_url = f"file:///{os.path.abspath(cls.app_path)}"
    
    @classmethod
    def tearDownClass(cls):
        """Fermeture du navigateur."""
        cls.driver.quit()
    
    def setUp(self):
        """Préparation avant chaque test."""
        self.driver.get(self.app_url)
        # Vider le localStorage pour chaque test
        self.driver.execute_script("localStorage.clear();")
        self.driver.refresh()
        time.sleep(0.5)
    
    def get_task_input(self):
        """Retourne le champ de saisie des tâches."""
        return self.driver.find_element(By.ID, "task-input")
    
    def get_add_button(self):
        """Retourne le bouton d'ajout."""
        return self.driver.find_element(By.ID, "add-btn")
    
    def get_task_list(self):
        """Retourne la liste des tâches."""
        return self.driver.find_element(By.ID, "task-list")
    
    def get_task_items(self):
        """Retourne tous les éléments de tâche."""
        return self.driver.find_elements(By.CLASS_NAME, "task-item")
    
    def add_task(self, text):
        """Ajoute une tâche avec le texte donné."""
        input_field = self.get_task_input()
        input_field.clear()
        input_field.send_keys(text)
        self.get_add_button().click()
        time.sleep(0.3)
    
    # ========================================
    # Test 1: Ajouter une tâche
    # ========================================
    def test_01_add_single_task(self):
        """TC-E2E-001: Vérifier l'ajout d'une tâche."""
        task_text = "Acheter du pain"
        
        # Ajouter la tâche
        self.add_task(task_text)
        
        # Vérifier que la tâche apparaît dans la liste
        task_items = self.get_task_items()
        self.assertEqual(len(task_items), 1, "Une tâche devrait être présente")
        
        # Vérifier le texte de la tâche
        task_span = task_items[0].find_element(By.CLASS_NAME, "task-text")
        self.assertEqual(task_span.text, task_text)
        
        # Vérifier les statistiques
        total_count = self.driver.find_element(By.ID, "total-count")
        self.assertEqual(total_count.text, "1")
    
    def test_02_add_multiple_tasks(self):
        """TC-E2E-002: Vérifier l'ajout de plusieurs tâches."""
        tasks = ["Tâche 1", "Tâche 2", "Tâche 3"]
        
        for task in tasks:
            self.add_task(task)
        
        task_items = self.get_task_items()
        self.assertEqual(len(task_items), 3, "3 tâches devraient être présentes")
        
        total_count = self.driver.find_element(By.ID, "total-count")
        self.assertEqual(total_count.text, "3")
    
    def test_03_cannot_add_empty_task(self):
        """TC-E2E-003: Vérifier qu'on ne peut pas ajouter une tâche vide."""
        # Essayer de soumettre avec un champ vide
        self.get_add_button().click()
        time.sleep(0.3)
        
        task_items = self.get_task_items()
        self.assertEqual(len(task_items), 0, "Aucune tâche ne devrait être ajoutée")
    
    # ========================================
    # Test 2: Marquer une tâche comme complétée
    # ========================================
    def test_04_mark_task_completed(self):
        """TC-E2E-004: Vérifier le marquage d'une tâche comme complétée."""
        self.add_task("Tâche à compléter")
        
        # Cliquer sur la checkbox
        checkbox = self.driver.find_element(By.CLASS_NAME, "task-checkbox")
        checkbox.click()
        time.sleep(0.3)
        
        # Vérifier que la tâche est marquée comme complétée
        task_item = self.get_task_items()[0]
        self.assertIn("completed", task_item.get_attribute("class"))
        
        # Vérifier les statistiques
        completed_count = self.driver.find_element(By.ID, "completed-count")
        self.assertEqual(completed_count.text, "1")
        
        pending_count = self.driver.find_element(By.ID, "pending-count")
        self.assertEqual(pending_count.text, "0")
    
    def test_05_toggle_task_completion(self):
        """TC-E2E-005: Vérifier le basculement de l'état d'une tâche."""
        self.add_task("Tâche toggle")
        
        checkbox = self.driver.find_element(By.CLASS_NAME, "task-checkbox")
        
        # Premier clic: compléter
        checkbox.click()
        time.sleep(0.2)
        task_item = self.get_task_items()[0]
        self.assertIn("completed", task_item.get_attribute("class"))
        
        # Deuxième clic: décompléter
        checkbox = self.driver.find_element(By.CLASS_NAME, "task-checkbox")
        checkbox.click()
        time.sleep(0.2)
        task_item = self.get_task_items()[0]
        self.assertNotIn("completed", task_item.get_attribute("class"))
    
    # ========================================
    # Test 3: Supprimer une tâche
    # ========================================
    def test_06_delete_task(self):
        """TC-E2E-006: Vérifier la suppression d'une tâche."""
        self.add_task("Tâche à supprimer")
        
        # Vérifier qu'il y a une tâche
        self.assertEqual(len(self.get_task_items()), 1)
        
        # Supprimer la tâche (hover pour révéler le bouton, puis clic)
        task_item = self.get_task_items()[0]
        delete_btn = task_item.find_element(By.CLASS_NAME, "delete-btn")
        
        # Forcer l'affichage du bouton et cliquer
        self.driver.execute_script("arguments[0].click();", delete_btn)
        time.sleep(0.3)
        
        # Vérifier que la tâche est supprimée
        self.assertEqual(len(self.get_task_items()), 0)
        
        # Vérifier les statistiques
        total_count = self.driver.find_element(By.ID, "total-count")
        self.assertEqual(total_count.text, "0")
    
    # ========================================
    # Test 4: Filtrer les tâches
    # ========================================
    def test_07_filter_pending_tasks(self):
        """TC-E2E-007: Vérifier le filtre pour les tâches en cours."""
        # Ajouter des tâches
        self.add_task("Tâche en cours")
        self.add_task("Tâche complétée")
        
        # Compléter la deuxième tâche
        checkboxes = self.driver.find_elements(By.CLASS_NAME, "task-checkbox")
        checkboxes[0].click()  # La plus récente (index 0)
        time.sleep(0.2)
        
        # Filtrer par "En cours"
        filter_pending = self.driver.find_element(By.ID, "filter-pending")
        filter_pending.click()
        time.sleep(0.3)
        
        # Vérifier qu'une seule tâche est visible
        visible_tasks = self.get_task_items()
        self.assertEqual(len(visible_tasks), 1)
    
    def test_08_filter_completed_tasks(self):
        """TC-E2E-008: Vérifier le filtre pour les tâches terminées."""
        self.add_task("Tâche 1")
        self.add_task("Tâche 2")
        
        # Compléter une tâche
        checkbox = self.driver.find_element(By.CLASS_NAME, "task-checkbox")
        checkbox.click()
        time.sleep(0.2)
        
        # Filtrer par "Terminées"
        filter_completed = self.driver.find_element(By.ID, "filter-completed")
        filter_completed.click()
        time.sleep(0.3)
        
        visible_tasks = self.get_task_items()
        self.assertEqual(len(visible_tasks), 1)
    
    def test_09_filter_all_tasks(self):
        """TC-E2E-009: Vérifier le filtre pour toutes les tâches."""
        self.add_task("Tâche 1")
        self.add_task("Tâche 2")
        
        # Compléter une tâche
        checkbox = self.driver.find_element(By.CLASS_NAME, "task-checkbox")
        checkbox.click()
        time.sleep(0.2)
        
        # Appliquer le filtre "Terminées" puis revenir à "Toutes"
        self.driver.find_element(By.ID, "filter-completed").click()
        time.sleep(0.2)
        self.driver.find_element(By.ID, "filter-all").click()
        time.sleep(0.3)
        
        visible_tasks = self.get_task_items()
        self.assertEqual(len(visible_tasks), 2)
    
    # ========================================
    # Test 5: Persistence des données
    # ========================================
    def test_10_data_persistence_after_reload(self):
        """TC-E2E-010: Vérifier la persistence après rechargement."""
        task_text = "Tâche persistante"
        self.add_task(task_text)
        
        # Rafraîchir la page
        self.driver.refresh()
        time.sleep(0.5)
        
        # Vérifier que la tâche est toujours là
        task_items = self.get_task_items()
        self.assertEqual(len(task_items), 1)
        
        task_span = task_items[0].find_element(By.CLASS_NAME, "task-text")
        self.assertEqual(task_span.text, task_text)
    
    def test_11_completed_state_persists(self):
        """TC-E2E-011: Vérifier la persistence de l'état complété."""
        self.add_task("Tâche")
        
        # Compléter la tâche
        checkbox = self.driver.find_element(By.CLASS_NAME, "task-checkbox")
        checkbox.click()
        time.sleep(0.3)
        
        # Rafraîchir
        self.driver.refresh()
        time.sleep(0.5)
        
        # Vérifier l'état
        task_item = self.get_task_items()[0]
        self.assertIn("completed", task_item.get_attribute("class"))
    
    # ========================================
    # Test 6: Actions globales
    # ========================================
    def test_12_clear_completed_tasks(self):
        """TC-E2E-012: Vérifier la suppression des tâches terminées."""
        self.add_task("Tâche 1")
        self.add_task("Tâche 2")
        self.add_task("Tâche 3")
        
        # Compléter deux tâches
        checkboxes = self.driver.find_elements(By.CLASS_NAME, "task-checkbox")
        checkboxes[0].click()
        time.sleep(0.2)
        checkboxes = self.driver.find_elements(By.CLASS_NAME, "task-checkbox")
        checkboxes[1].click()
        time.sleep(0.2)
        
        # Supprimer les tâches terminées
        clear_btn = self.driver.find_element(By.ID, "clear-completed")
        clear_btn.click()
        time.sleep(0.3)
        
        # Vérifier qu'il reste une seule tâche
        self.assertEqual(len(self.get_task_items()), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
