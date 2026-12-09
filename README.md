# Simple DevOps Flask App

A beginner-friendly Flask app that returns a welcome message on port 5000.

## Eight project steps

1. **Create the app:** Add `app.py` and `requirements.txt` to the project folder.  
   *Screenshot:* project files in the folder.
2. **Set up Git:** Run `git init`, `git config user.name "Your Name"`, `git config user.email "you@example.com"`, then `git status`, `git add .`, and `git commit -m "Add Flask starter app"`.  
   *Screenshot:* Git status and commit output.
3. **Connect GitHub:** Create an empty GitHub repository, then run `git remote add origin https://github.com/USERNAME/REPOSITORY.git`, `git branch -M main`, and `git push -u origin main`.  
   *Screenshot:* GitHub repository showing the pushed `main` branch.
4. **Use a pull request:** Run `git switch -c feature/about-page`, edit `app.py`, then `git add app.py`, `git commit -m "Add about page"`, and `git push -u origin feature/about-page`. Open a PR to `main` on GitHub and merge it.  
   *Screenshot:* the merged PR on GitHub.
5. **Build the image:** Run `docker build -t devops-flask-app:1.0 .` and `docker images devops-flask-app`.  
   *Screenshot:* the image listed in the terminal.
6. **Run and test:** Run `docker run -d --name devops-flask-container -p 5000:5000 devops-flask-app:1.0`; visit `http://localhost:5000` and `http://localhost:5000/about` in a browser.  
   *Screenshot:* the welcome message in the browser.
7. **Manage the container:** Run `docker ps`, `docker logs devops-flask-container`, `docker stop devops-flask-container`, `docker start devops-flask-container`, then `docker rm -f devops-flask-container`.  
   *Screenshot:* container status and logs in the terminal.
8. **Record the instructions:** Save these steps and commands in `README.md`. Test the app at `http://localhost:5000`.  
   *Screenshot:* this README open in the editor.

## Run locally

Install Python 3 and Docker. To run without Docker:

```powershell
python -m pip install -r requirements.txt
python app.py
```

In another terminal, test with `curl http://localhost:5000` and `curl http://localhost:5000/about`. Docker commands are shown in steps 5–7 above.
