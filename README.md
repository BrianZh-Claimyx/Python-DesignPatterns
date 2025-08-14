# Goals for the Implementation  
<p>Your task is to implement two design patterns in Python: the Singleton pattern and the Factory pattern, using an "Animal Shelter" theme where a single shelter manager oversees animal adoptions, and a factory creates different types of animals.</p>

> Specific objectives:  
> - Implement the Singleton pattern in the ShelterManager class to ensure only one instance exists. It should support adopting animals and listing adopted animals.  
> - Implement the Factory pattern in the AnimalFactory class to create different animal types (support at least "dog" and "cat") based on input, with each animal having a unique behavior (e.g., sound).  
> - Test your implementation in a main() function: Get the singleton manager, use the factory to create animals, adopt them, list the adopted animals, and verify singleton behavior (e.g., multiple calls return the same instance).  