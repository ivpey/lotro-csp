from flask import Flask, request, render_template, session
from uuid import uuid4
from datetime import timedelta

from data.py.queryDB import queryDB

app = Flask(__name__, static_folder = 'data')
app.config['SECRET_KEY'] = 'AMRSONPL'
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(minutes = 5)

# Class Instances Per User
# each user session gets its own class instances which we store here against a unique userID
cipu = {}
def session_handler(session):
    if 'user' not in session:
        session['user'] = str(uuid4().hex)

    try:
        curr_sess = cipu[session['user']]
        return curr_sess
    except:
        cipu[session['user']] = {
            'active_item': None
        }
        return cipu[session['user']]

@app.route('/')
def home():
    character = session_handler(session)

    return render_template(
        'index.html',
        active_item = character['active_item'] if character['active_item'] is None else character['active_item'].to_display()
    )

@app.route('/search_items', methods=['POST'])
def search_items():
    if request.form.get('item_name') == '':
            return []

    search_res_list = queryDB(
        item_name = request.form.get('item_name'),
        item_id = request.form.get('item_id'),
        item_type = request.form.get('item_type'),
        item_slot = request.form.get('item_slot')
    )

    return [search_res.to_display() for search_res in search_res_list]

@app.route('/set_active_item', methods = ['POST'])
def set_active_item():
    character = session_handler(session)

    character['active_item'] = queryDB(item_id = request.form.get('id'))[0]

    return character['active_item'].to_display()

@app.route('/set_active_essence', methods = ['POST'])
def set_active_item_essence():
    character = session_handler(session)

    # removing an essence
    if request.form.get('id') == 'null':
        character['active_item'].itemessences[request.form.get('slot_type')][int(request.form.get('slot_idx'))].removeEssence()
        return character['active_item'].to_display()

    ess = queryDB(item_id = request.form.get('id'))[0]

    character['active_item'].itemessences[request.form.get('slot_type')][int(request.form.get('slot_idx'))].addEssence(ess)

    return character['active_item'].to_display()

@app.route('/get_active_item', methods = ['GET'])
def get_active_item():
    character = session_handler(session)
    return character['active_item'].to_display() if character['active_item'] is not None else {}

if __name__ == '__main__':  
   app.run(host = '0.0.0.0', port = 5000, debug = False)