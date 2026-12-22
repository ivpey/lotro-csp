# From DB to (a very basic) UI

Having prepared the database, I thought it would be fun to think about UI next instead of starting with the API design.

Since I am using the Python web app framework Flask, getting the data from the back-end to the front-end can happen in two ways:
- server-side rendering through Jinja2 templates - it is PHP all over again with `.html` files being sprinkled with commands that perform Python logic (loops, conditionals, etc.) and output HTML markup
- async JavaScript calls to the API endpoints and "live" updating of DOM elements

## Implementing search and tooltips

From a UX perspective, I am a big fan of **search-as-you-type**.

The important thing with it is that you do NOT want to hit the API / DB on every keypress but rather once there is a pause in the typing. This is the concept of a **debounce** - hook a `keyup` (i.e., release of a pressed button) event listener to the search bar, set up a timer of ~350ms and refresh it on every key press; only when the timer runs out do you actually send the request to the back-end. The back-end then takes the search term, normalizes it, queries the DB, and returns a JSON response.

How the JSON becomes HTML markup depends on how we implement the tooltip system. There are two ways for this:
- one tooltip per element which can trigger it - needs a lot more HTML markup, which is not complicated to produce (being handled by the templating system) but clutters the page on inspection/debugging; showing and hiding the tooltip has zero dependence on JS unless the tooltip needs to follow the mouse cursor
- one tooltip for the entire page - lots of supporting JS needed but makes more sense in my eyes since only one tooltip can be active at any given point, plus then an "item" (search result or equipped one) carries its own data.

The second option seemed more challenging to implement so I went for it. In practical terms, each has downsides but none of them are massive inconveniences. The single-tooltip-per-page approach means that data for the tooltip has to live somewhere on the page already in order to be picked up by JS and transferred to the tooltip. I achieve this through data-* attributes which are pretty straightforward to populate with JS, but should not be any trouble with Jinja2 either.

Example with a search result:

```
<li
    data-has-tooltip="true"
    data-item-info="{
        "itemessences":{
            "BASIC":[null,null]
        },
        "itemicon":"1093054727-1090519044-1091947416",
        "itemid":1879514857,
        "itemlevel":567,
        "itemname":"Veteran Sage's Coat",
        "itemquality":"INCOMPARABLE",
        "itemslot":"Chest",
        "itemstats":{
            "Critical Rating":18645,
            "Tactical Mastery Rating":4631,
            "Vitality":3784
        },
        "itemtype":"Light armour"
    }"
>
    Veteran Sage's Coat
</li>
```

One consideration when modifying the DOM through JS is that every change can trigger a reflow (recalculation of element positions) and/or a repaint (redrawing of the elements on screen). A repaint is less resource-intensive than a reflow, but a reflow is mandatory when adding or removing DOM elements. So we need to be careful when appending, say, hundreds of search results. To do it one-by-one would noticeably slow down the browser, which is why `DocumentFragment`s exist. They are a virtual DOM element to which we can append as needed in a loop, and then in one fell swoop append this already built structure to the real page.

## Applying OOP

While working on this, YouTube recommended me a video on Pydantic which made me toy with the idea of actually setting up an `Item` class right now and returning that from my `/search` endpoint.

I ended up not using Pydantic, but rather a simple `dataclass` - they are amazing for saving on boilerplate compared to regular classes.

My `Item` class will only have properties and no methods. It can represent items and essences which leaves me to create some sort of `Slot` class to handle equipping and unequipping plus validation. Ultimately, I plan that everything will be collected in a `Character_Sheet` class.

Back to the `Item` class. It takes a DB response and maps the columns to properties with one caveat - the JSON data comes as a string and needs to be `json.loads()`-ed in a `__post_init__` hook. There are two properties where this is necessary:
- `itemstats` for which the simple conversion is enough, and
- `itemessences` which I need to additionally transform into a list of `EssenceSlot` class instances
```
@dataclass
class EssenceSlot():
    slot_type: Literal['BASIC', 'WAR', 'NECK', 'BACK', 'PRIMARY', 'VITAL']
    item: None|Item = None

    def addEssence(self, essence:Item):
        if essence.itemslot != self.slot_type:
            raise TypeError(f'A {essence.itemslot} essence cannot go in a {self.slot_type} slot.')

        self.item = essence

    def removeEssence(self):
        self.item = None
```

Dataclasses can also be turned into a dictionary - which is what we need the API to return - but in my case the structure is a bit more complicated so I had to write a custom transform method. This was a great place to handle the naming of stats. In the DB I keep them named the same way as they are in [Giseldah's CalcStat plugin](https://www.lotrointerface.com/downloads/info1022-CalcStat.html) since this plugin is actually going to power all the stat conversions in my app.

## Deployment

Since there is finally a usable piece of front-end to this whole story, I started thinking how to publish the app.

For Python hosting, [Render](render.com) is the service I plan to use. However, my app comes with 7 700+ item icons which I would not want to use GitHub to host. In general I do not think any such artifacts should be hosted on GitHub, period. The only exception could be for the SQLite database since this one needs to actually go on the Render service.

For the icons, Cloudflare Pages seems to be a recommended way for storing static files. They have an upload limit of 1 000 files through their Web GUI, and it seems that each upload is treated as a new deployment such that it replaces whatever has been uploaded previously. A workaround is to use NodeJS and something called Wrangler.

For this, first I had to install NodeJS. Then in a Command Prompt terminal
```
npx wrangler login
```

which will install Wrangler and log into the Cloudflare account requesting permissions. After granting the permissions,
```
npx wrangler pages project create my-project-name
```
and when prompted, enter `main` as the production branch name. Then,
```
npx wrangler pages deploy path/to/folder
```
where the folder path may need to be in quotes if it contains e.g. a username with a space. If it is successfull, an upload spinner will appear and will quickly transfer everything.

For Render the repo also needs a `requirements.txt` and then it is a simple matter of committing to GitHub and going on Render to connect to the repo and to deploy using the latest commit.