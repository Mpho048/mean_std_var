import numpy as np 


def get_values(array, calc = "mean"):
    if array.shape != (3,3):
        raise ValueError("Array shape must be (3,3)")
    
    words = []
    # Standardizing the numpy calls for all stats
    if calc == "mean":
        a0, a1, flat = np.mean(array, axis=0), np.mean(array, axis=1), np.mean(array)
        
    elif calc == "var":
        a0, a1, flat = np.var(array, axis=0), np.var(array, axis=1), np.var(array)
        
    elif calc == "std":
        a0, a1, flat = np.std(array, axis=0), np.std(array, axis=1), np.std(array)
        
    elif calc == "max":
        a0, a1, flat = np.max(array, axis=0), np.max(array, axis=1), np.max(array)
        
    elif calc == "min":
        a0, a1, flat = np.min(array, axis=0), np.min(array, axis=1), np.min(array)
        
    elif calc == "sum":
        a0, a1, flat = np.sum(array, axis=0), np.sum(array, axis=1), np.sum(array)

    # Always return [axis0, axis1, flattened]
    return [a0.tolist(), a1.tolist(), flat.tolist() if hasattr(flat, 'tolist') else flat]




def calculate(numbers):
    if len(numbers) < 9:
        raise ValueError("List must contain nine numbers")
    arr = np.array(numbers).reshape(3,3)
    data = {
    "mean" : get_values(arr,"mean"),
    "variance" : get_values(arr,"var"),
    "standard deviation" : get_values(arr ,"std"),
    "max" : get_values(arr,"max"),
    "min"  : get_values(arr,"min"),
    "sum" : get_values(arr,"sum"),
    }
    return data
     
