import random
import string
from math import *

def randomCharacter():
    """
    Generates a single random character.
    includes uppercase, lowercase, numbers, symbols, and spaces.
    """
    # Combine all standard characters into one pool
    allowed_chars = string.ascii_letters + string.digits + string.punctuation + " "
    return random.choice(allowed_chars)

class DNA:
    """
    Represents a single 'individual' in our population.
    """
    def __init__(self, length):
        self.genes = []
        self.fitness = 0
        for i in range(length):
            self.genes.append(randomCharacter())
    
    def crossover(self, partner):
        """
        Simulates reproduction by splitting genes at a random midpoint.
        """
        child = DNA(len(self.genes))
        midpoint = random.randint(0, len(self.genes))
        
        for i in range(len(child.genes)):
            if i > midpoint:
                child.genes[i] = self.genes[i]
            else:
                child.genes[i] = partner.genes[i]
        return child

def generateRandomPopulation(n, target): 
    """Creates the initial generation (generation 0)."""
    population = []
    for i in range(n):
        population.append(DNA(len(target)))
    return population

def calculateFitness(target, pop):
    """Scores every individual based on how closely their string matches the target."""
    for i in pop:
        score = 0
        for j in range(len(target)):
            if i.genes[j] == target[j]:
                score += 1
        # i.fitness = score / len(target)
        
        # Calculate the raw percentage (0.0 to 1.0)
        raw_fitness = score / len(target)
        
        # Square the result for exponential scaling! 
        i.fitness = raw_fitness ** 2

def generateMatingPool(pop):
    """Creates a 'lottery pool' favoring higher fitness scores."""
    mating_pool = []
    for e in pop:
        n = floor(e.fitness * 100)
        for i in range(n):
            mating_pool.append(e)
    return mating_pool

def breedNewPopulation(n, mating_pool):
    """Creates the next generation by picking parents from the mating pool."""
    new_pop = []
    for i in range(n):
        parent_a = random.choice(mating_pool)
        parent_b = random.choice(mating_pool)
        child = parent_a.crossover(parent_b)
        new_pop.append(child)
    return new_pop

def mutatePopulation(population, mutation_rate):
    """Introduces tiny random changes to the population."""
    for e in population:
        for c in range(len(e.genes)):
            if random.random() < mutation_rate:
                e.genes[c] = randomCharacter()
    return population

def checkForWinners(population, target):
    """Prints strings and stops the loop if the target is found."""
    for e in population:
        print("Generation:", generation, "".join(e.genes))
        if "".join(e.genes) == target:
            print("TARGET REACHED:", "".join(e.genes))
            return True
    return False

# ==========================================
# MAIN EXECUTION BLOCK
# ==========================================

# 1. Setup the initial conditions
target = input("Enter target string:") 
n = 150 # Increased population size helps process the much larger character pool faster
population = generateRandomPopulation(n, target)
mutation_rate = 0.01 
generation = 0

# 2. The Evolutionary Loop
while not checkForWinners(population, target): 
    calculateFitness(target, population)
    
    # Safety check: If the mating pool is empty (no one got a single letter right), 
    # keep the current population but mutate them heavily to find a foothold.
    mating_pool = generateMatingPool(population)
    if len(mating_pool) == 0:
        population = mutatePopulation(population, 0.5)
        generation += 1
        continue
        
    population = breedNewPopulation(n, mating_pool)
    generation += 1
    population = mutatePopulation(population, mutation_rate)