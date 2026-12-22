from flask import Flask, request, render_template
import sqlite3
import unicodedata

from config import DATA_DIR

from data.py_classes.class_Item import Item

app = Flask(__name__, static_folder = 'data')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/search')
def search_db():
    search_for:str = request.args.get('term')
    search_for = ''.join(c for c in unicodedata.normalize('NFD', search_for) if unicodedata.category(c) != 'Mn')

    if search_for == '':
        return []

    with sqlite3.connect(DATA_DIR/'lotro-csp.db') as db:
        # this makes the result of the cursor a dict-like object
        db.row_factory = sqlite3.Row
        matching_items = db.cursor().execute(
            """
                select id as itemid,
                       display_name as itemname,
                       icon as itemicon,
                       quality as itemquality,
                       base_level as itemlevel,
                       type as itemtype,
                       slot as itemslot,
                       stats_at_base_level as itemstats,
                       essence_slots as itemessences
                from items
                where name_normalized like ?
                order by base_level desc
                limit 100
            """,
            (f'%{search_for}%',)
        ).fetchall()

    return [Item(**dict(single_item)).to_display() for single_item in matching_items]

if __name__ == '__main__':  
   app.run(host = '0.0.0.0', port = 5000, debug = False)