# Reflection 

## What Copilot Generated
GitHub Copilot helped generate two main functions:

- `load_data(file_path: str)` – to load the CSV file into a DataFrame  
- `clean_column_names(df)` – to standardize column names  
 I described to copilot with comments what each of the functions should do and it told me to write this code 

## What I changed 
- Updated column names to match the actual data  (`qty` instead of `quantity`)  
- Added `convert_columns_to_numeric` to ensure `price` and `qty` are numeric  
- Added `strip_whitespace` to clean string columns  
- had to adjust missing data handeling and removing invalid rows to work with the numeric conversion 

## What I Learned
- I learned that you can use copilot to help assist you in generating functions and data cleaning needs to be done in order for there to be good organization 
I also learned that when cleaning data you need to look at specific traits of that data and cater your code to go with it
You can also clean a lot of data at once with certain functions 
