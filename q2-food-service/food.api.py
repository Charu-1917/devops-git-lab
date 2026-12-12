from http.server import BaseHTTPRequestHandler, HTTPServer
class H(BaseHTTPRequestHandler):
     def do_GET(self):
         self.send-response(200); self.end_headers()
         self.wfile.write(b "OK" if self.path == "/health" else b"Food API"
cat << 'EOF' > food.api.py
from http.server import BaseHTTPRequestHandler, HTTPServer
class H(BaseHTTPRequestHandler):
     def do_GET(self):
         self.send_response(200); self.end_headers()
         self.wfile.write(b"OK" if self.path == "/health" else b"Food API"

echo "print('Food API OK')" > food_api.py
echo -e "FROM python:3.12-slim\nWORKDIR /app\nCOPY food_api.py .\nCMD[\"python\", \"food_api.py\"]"
mkdir -p ~/devops-git-lab/.github/workflows
echp -e "name: Food CI\non: [push]\njobs: \n ci:\n   runs-on: ubuntu-latest\n    steps:\n     -uses: action/checkout@v4\n      -run: python -m py_complie q2-food-service/food_api.py" > ~/devops-git-lab/.github/workflows/ci.yml
cd ~/devops-git-lab && git add. && git commit -m "Q2 food CI" && git push 
