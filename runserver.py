import sys 
sys.dont_write_bytecode = True
from ganymede_marketplace import app

app.run(debug=True)