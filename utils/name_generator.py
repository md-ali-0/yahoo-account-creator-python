"""
Name Generator utility for Yahoo Account Creator
"""

import random
import os
import csv
import json

class NameGenerator:
    """Generate random names or use names from a list"""
    
    # First names and last names lists for random generation
    FIRST_NAMES = [
        "John", "Mary", "James", "Patricia", "Robert", "Jennifer", "Michael", "Linda", 
        "William", "Elizabeth", "David", "Susan", "Richard", "Jessica", "Joseph", "Sarah",
        "Thomas", "Karen", "Charles", "Nancy", "Christopher", "Lisa", "Daniel", "Margaret",
        "Matthew", "Betty", "Anthony", "Sandra", "Mark", "Ashley", "Donald", "Emily",
        "Steven", "Kimberly", "Andrew", "Donna", "Paul", "Michelle", "Joshua", "Dorothy",
        "Kenneth", "Carol", "Kevin", "Amanda", "Brian", "Melissa", "George", "Deborah",
        "Timothy", "Stephanie", "Ronald", "Rebecca", "Jason", "Laura", "Edward", "Helen",
        "Jeffrey", "Sharon", "Ryan", "Cynthia", "Jacob", "Kathleen", "Gary", "Amy"
    ]
    
    LAST_NAMES = [
        "Smith", "Johnson", "Williams", "Jones", "Brown", "Davis", "Miller", "Wilson",
        "Moore", "Taylor", "Anderson", "Thomas", "Jackson", "White", "Harris", "Martin",
        "Thompson", "Garcia", "Martinez", "Robinson", "Clark", "Rodriguez", "Lewis", "Lee",
        "Walker", "Hall", "Allen", "Young", "Hernandez", "King", "Wright", "Lopez",
        "Hill", "Scott", "Green", "Adams", "Baker", "Gonzalez", "Nelson", "Carter",
        "Mitchell", "Perez", "Roberts", "Turner", "Phillips", "Campbell", "Parker", "Evans",
        "Edwards", "Collins", "Stewart", "Sanchez", "Morris", "Rogers", "Reed", "Cook",
        "Morgan", "Bell", "Murphy", "Bailey", "Rivera", "Cooper", "Richardson", "Cox"
    ]
    
    def __init__(self, config_path="config.json"):
        """Initialize with configuration"""
        self.config = self._load_config(config_path)
        self.name_list = []
        
        if self.config["name_generator"]["use_name_list"]:
            self._load_name_list()
            
    def _load_config(self, config_path):
        """Load configuration from JSON file"""
        try:
            with open(config_path, 'r') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading config: {e}")
            # Return default config if file can't be loaded
            return {
                "name_generator": {
                    "use_random_names": True,
                    "use_name_list": False,
                    "name_list_file": "name_lists.txt"
                }
            }
            
    def _load_name_list(self):
        """Load names from the name list file"""
        name_file = self.config["name_generator"]["name_list_file"]
        
        if not os.path.exists(name_file):
            print(f"Name list file not found: {name_file}")
            return
            
        try:
            with open(name_file, 'r') as f:
                if name_file.endswith('.csv'):
                    reader = csv.reader(f)
                    for row in reader:
                        if len(row) >= 2:  # Ensure we have first and last name
                            self.name_list.append((row[0], row[1]))
                else:
                    # Assume plain text with first and last names separated by space
                    for line in f:
                        parts = line.strip().split()
                        if len(parts) >= 2:
                            first = parts[0]
                            last = ' '.join(parts[1:])
                            self.name_list.append((first, last))
        except Exception as e:
            print(f"Error loading name list: {e}")
            
    def get_random_name(self):
        """Get a random first and last name"""
        first_name = random.choice(self.FIRST_NAMES)
        last_name = random.choice(self.LAST_NAMES)
        return first_name, last_name
        
    def get_name_from_list(self):
        """Get a name from the loaded list"""
        if not self.name_list:
            return self.get_random_name()
            
        return random.choice(self.name_list)
        
    def get_name(self):
        """Get a name based on configuration"""
        if self.config["name_generator"]["use_name_list"] and self.name_list:
            return self.get_name_from_list()
        else:
            return self.get_random_name()