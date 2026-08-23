import random
import string
from math import *

def randomCharacter():
    """
    Generates a single random character.
    Returns a random lowercase letter (a-z) or a space.
    """
    character = random.choice(string.ascii_lowercase + " ")
    return character

class DNA:
    """
    Represents a single 'individual' in our population.
    Each individual has a 'chromosome' (a string of characters) and a fitness score.
    """
    def __init__(self, length):
        self.genes = []
        self.fitness = 0
        # Initialize with a completely random string of the target length
        for i in range(length):
            self.genes.append(randomCharacter())
    
    def crossover(self, partner):
        """
        Simulates reproduction. Combines the genes of this DNA (self) 
        and another DNA (partner) to create a child.
        """
        child = DNA(len(self.genes))
        # Pick a random point to split the genes
        midpoint = random.randint(0, len(self.genes))
        
        for i in range(len(child.genes)):
            # Child gets genes from 'self' after the midpoint
            if i > midpoint:
                child.genes[i] = self.genes[i]
            # Child gets genes from 'partner' before the midpoint
            else:
                child.genes[i] = partner.genes[i]
        return child

def generateRandomPopulation(n, target): 
    """
    Creates the initial generation (generation 0).
    Generates a list of 'n' individuals, each with completely random genes.
    """
    population = []
    for i in range(n):
        population.append(DNA(len(target)))
    return population

def calculateFitness(target, pop):
    """
    Scores every individual based on how closely their string matches the target.
    Score is a percentage: 1.0 is a perfect match, 0.5 is 50% correct, etc.
    """
    for i in pop:
        score = 0
        for j in range(len(target)):
            if i.genes[j] == target[j]:
                score += 1
        i.fitness = score / len(target)

def generateMatingPool(pop):
    """
    Creates a 'lottery pool' for breeding. 
    Individuals with higher fitness scores get their names put in the hat more times,
    making them more likely to be picked as parents.
    """
    mating_pool = []
    for e in pop:
        # Multiply fitness by 100 to get a whole number of 'tickets'
        n = floor(e.fitness * 100)
        for i in range(n):
            mating_pool.append(e)
    return mating_pool

def breedNewPopulation(n, mating_pool):
    """
    Creates the next generation by picking parents from the mating pool 
    and combining their genes.
    """
    new_pop = []
    for i in range(n):
        # Randomly select two parents from the pool
        parent_a = random.choice(mating_pool)
        parent_b = random.choice(mating_pool)
        # Create a child and add it to the new population
        child = parent_a.crossover(parent_b)
        new_pop.append(child)
    return new_pop

def mutatePopulation(population, mutation_rate):
    """
    Introduces tiny random changes to the population to keep the gene pool 
    diverse and prevent the algorithm from getting stuck.
    """
    for e in population:
        for c in range(len(e.genes)):
            # If a random number is less than our mutation rate, change the character
            if random.random() < mutation_rate:
                e.genes[c] = randomCharacter()
    return population

def checkForWinners(population, target):
    """
    Prints the current strings and checks if anyone perfectly matches the target.
    Returns True to stop the loop if the target is found.
    """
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
t = input("Enter target string:")
target = t.lower()
n = 40 # Population size
population = generateRandomPopulation(n, target)
mutation_rate = 0.01 # 1% chance for a gene to mutate
generation = 0

# 2. The Evolutionary Loop
# Keep running the lifecycle until an exact match is found
while not checkForWinners(population, target): 
    # Step A: Grade everyone
    calculateFitness(target, population)
    
    # Step B: Put the best performers into a breeding pool
    mating_pool = generateMatingPool(population)
    
    # Step C: Breed a brand new generation of 'n' individuals
    population = breedNewPopulation(n, mating_pool)
    
    generation += 1
    
    # Step D: Apply slight random mutations to the new generation
    population = mutatePopulation(population, mutation_rate)