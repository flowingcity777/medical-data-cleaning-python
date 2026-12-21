
medical_data = \
"""Marina Allison   ,27   ,   31.1 , 
#7010.0   ;Markus Valdez   ,   30, 
22.4,   #4050.0 ;Connie Ballard ,43 
,   25.3 , #12060.0 ;Darnell Weber   
,   35   , 20.6   , #7500.0;
Sylvie Charles   ,22, 22.1 
,#3022.0   ;   Vinay Padilla,24,   
26.9 ,#4620.0 ;Meredith Santiago, 51   , 
29.3 ,#16330.0;   Andre Mccarty, 
19,22.7 , #2900.0 ; 
Lorena Hodson ,65, 33.1 , #19370.0; 
Isaac Vu ,34, 24.8,   #7045.0"""

# Replace pound signs with dollar signs
updated_medical_data = medical_data.replace("#", "$")

# Count the medical records
num_records = updated_medical_data.count("$")
print(f"There are {num_records} medical records in the data.")

# Split individual records
medical_data_split = updated_medical_data.split(";")

medical_records = []
for record in medical_data_split:
    medical_records.append(record.split(","))

# Clean whitespace
medical_records_clean = []

for record in medical_records:
    record_clean = []
    for item in record:
        record_clean.append(item.strip())
    medical_records_clean.append(record_clean)

# Convert names to uppercase
for record in medical_records_clean:
    record[0] = record[0].upper()

# Create separate lists
names = []
ages = []
bmis = []
insurance_costs = []

for record in medical_records_clean:
    names.append(record[0])
    ages.append(record[1])
    bmis.append(record[2])
    insurance_costs.append(record[3])

# Display lists
print(f"Names: {names}")
print(f"Ages: {ages}")
print(f"BMIs: {bmis}")
print(f"Insurance costs: {insurance_costs}")

# Calculate average BMI
total_bmi = 0

for bmi in bmis:
    total_bmi += float(bmi)

average_bmi = total_bmi / len(bmis)
print(f"Average BMI: {average_bmi:.2f}")

# Calculate average insurance cost
total_insurance_cost = 0

for cost in insurance_costs:
    total_insurance_cost += float(cost.strip("$"))

average_insurance_cost = total_insurance_cost / len(insurance_costs)

print(f"Average Insurance Cost: ${average_insurance_cost:,.2f}")

# Display individual medical records
for i in range(len(names)):
    print(
        f"{names[i]} is {ages[i]} years old "
        f"with a BMI of {bmis[i]} "
        f"and an insurance cost of {insurance_costs[i]}."
    )
