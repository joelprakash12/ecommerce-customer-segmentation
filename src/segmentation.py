##Segementation of customers based on their purchasing behavior

def segment_customers(clean_orders): # Function to segment customers based on their purchase amount
    segments = {
        "VIP": [], 
        "High": [],  ## Dictionary of lists to hold the segments
        "Medium": [], 
        "Low": []
    }
    
    # Classify customers based on their purchase amount into VIP, High, Medium, and Low segments
    for o in clean_orders: ##Loop through the cleaned orders 
        amt = o["amount"] ## Get the amount of each order        
        if amt >= 2000:
            segments["VIP"].append(amt)
        elif amt >=1000:
            segments["High"].append(amt)
        elif amt >=500:
            segments["Medium"].append(amt)
        else:
            segments["Low"].append(amt)

    return segments # Return the segmented customers

##----------Region analysis -----###

def region_analysis(clean_orders):
    regions_groups = {} # Dictionary bucket to hold the total amount spent in each region

    for o in clean_orders: ## Loop through the cleaned orders
        region = o["region"] ## Get the region of each order

        if region not in regions_groups:
            regions_groups[region] = [] ## If the region is not already in the dictionary, add it with an empty list

            regions_groups[region].append(o["amount"]) ## Append the amount of each order to the corresponding region in the dictionary

    return regions_groups ## Return the region analysis results 

####---Category analysis ---###

def category_analysis(clean_orders):
    category_groups = {} #category groups are stored in the dictinories

    for o in clean_orders: #Looping into clean orders
        cat = o["category"]

        if cat not in category_groups:
            category_groups[cat] = []

        category_groups[cat].append(o["amount"])
    
    return category_groups