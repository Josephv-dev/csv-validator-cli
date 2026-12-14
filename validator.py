def validate_row(row):
  return bool(row.get("id")) and float(row.get("amount", 0)) > 0 

if __name__ == "__main__":
  sample = {"id": "TX-101", "amount": "25,50"}
  assert validate_row(sample) is True 
  print("Validation passed!")
