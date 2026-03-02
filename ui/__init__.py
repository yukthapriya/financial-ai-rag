# From project root
find . -type d -maxdepth 1 | while read dir; do 
  if [ -d "$dir" ] && [ "$dir" != "." ]; then 
    touch "$dir/__init__.py"
  fi
done

touch __init__.py

# Then run
python run_dashboard.py