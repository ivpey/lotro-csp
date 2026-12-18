# Data sources

## Before

The options I was aware of for retrieving item data were two:
- the [Item Treasury](https://www.lotrointerface.com/downloads/info870-ItemTreasury.html) plugin which I suspected might maintain [its own items database](https://github.com/dt192/item-treasury-database). Unfortunately, I discovered that this database is a great source of item names but lacks item stats.
- [Lotro Wiki](https://lotro-wiki.com/wiki/Main_Page) which I found had an API.


I will be the first to admit that I had zero experience with the [MediaWiki API](https://www.mediawiki.org/wiki/API). In my hurry to get started on my project, I went for the Action API (advertised as providing "a much broader set of functionality") instead of the REST API.

Example output of the Action API:
```
"__NOTOC__<onlyinclude>{{Item Tooltip\n| mode={{{mode|}}}\n| arg={{{arg|}}}\n| name            = Veteran Sage's Coat\n| disambigpage    = Item:Veteran Sage's Coat\n| item_id         = 1879514857\n| icon            = 1093054727-1090519044-1091947416\n| quality         = Incomparable\n| item_level      = 567{{Color|lime|+}}\n| type            = Light Armour\n| slot            = Chest\n| bind            = BtAoA\n| armour          = 20,995\n| attrib          = +3,783 Vitality <br> +18645 Critical Rating <br> +4631 Tactical Mastery Rating\n| essences        = 2\n| durability      = 35\n| dur_class       = Normal\n| level           = 160\n| set             = Will of the Sage\n| sell            = {{Worth|s=136|c=23}}\n| disenchants     = {{disenchants|embers=300}}\n| first-category  = Update 46 new items\n}}</onlyinclude>\n== Item Information ==\n{{ScaledItem}}\n\n== Drop Info ==\nThis item is a possible drop from the following [[The Lord of the Rings Online: Kingdoms of Harad|Kingdoms of Harad]] Instances:\n* [[K\u00f4th Rau, the Wailing Hold]] ''(Tier 1 - Tier 3)''\nThis item is a possible drop from the [[Legion of Lhaereth]] in [[The Folly of Nagakh\u00eadi]] Raid."
```

Yup. Raw MediaWiki page template syntax (like you would use when editing a WikiPedia page for example) instead of pretty and structured JSON. There was a lot of splitting by `\n` and `=` and `<br>` and playing around with the results until I got it to a usable structure. Two other notable downsides:
- with the Action API you call up a single Wiki page and get its contents and metadata. Unlike a database, you can't run a few `GROUP BY` queries and see what the admissible values are for the fields you work with. Fetch a few dozen pages and make your own mental model, scrub. Or learn to use REST.
- you need to know exactly what you are looking for. No partial or fuzzy search - you have to get the name of the page 100% correct. This includes diacritics and special characters, even if the search function on the Wiki website normalizes the item names allowing e.g. "Damaged M `û`rai Artifact" to be found when typing "Damaged M`u`rai Artifact".

I really wish I had started off with the REST API instead like a normal person even though ultimately I worked out a stable way to process this data.

## After

By some luck I stumbled upon the [Lotro Companion items database](https://github.com/LotroCompanion/lotro-items-db) which contains full item data in XML format.

The first way I found to read XML in Python was `xml.etree.ElementTree` which exposes iterator objects for tree traversal. Convenient, but not practical or performant for direct usage in an app as every lookup becomes a loop over all items.

Still, data exploration was infinitely easier now. Visualizing the structure
```
root:ET.Element = ET.parse(SRC_DIR / 'items.xml').getroot()
for idx, unknown in enumerate(root.iter()):
    if idx >= 5:
        break
    print(unknown, unknown.attrib)
```

and finding all the unique values of the interesting fields
```
items:ET.Element = ET.parse(SRC_DIR / 'items.xml').getroot()
unique_categories = []
for idx, item in enumerate(items.iter('item')):
    c = item.get('category')
    if c not in unique_categories:
        unique_categories.append(c)
```
was a breeze, and allowed me to quickly identify the items about which I do not care in my app - cosmetics, mounts, recipes, housing decorations, grey items without stats, etc.

# Data storage

Ultimately, I needed to maintain somewhere the subset of items which are relevant for me. I settled on a SQLite database that I would have to develop a build pipeline for.

The biggest challenge was finding out how to parse the item stats which in the XML file were not final values, but instead certain identifiers which meant nothing to me. I ended up `asking AI` (full disclosure) to explain to me how to read this. Turns out that in game development, handling item / character / whatever stats is done via stat curves, multiples of which can exist for one and the same stat (to be applied to different items e.g. to let one item grow stronger quicker than another as its level increases).

To get the final stat value you find the points between which the level of the item / character / whatever falls and then perform linear interpolation. The identifiers in the XML file were IDs of stat progressions (curves) which lived in another XML file.

In the end, I created two tables in SQLite, `items` and `progressions`.

## Items table preview

| id         | display_name                     | name_normalized                  | icon                             | slot    | quality      | base_level | type    | stats_at_base_level                                        | progression_ids                                                                           | essences     |
|------------|----------------------------------|----------------------------------|----------------------------------|---------|--------------|------------|---------|------------------------------------------------------------|-------------------------------------------------------------------------------------------|--------------|
| 1879518147 | Heavy Ordâkhai Ring              | Heavy Ordakhai Ring              | 1093043478-1090519043-1091947416 | FINGER  | RARE         | 567        | JEWELRY | {"Might":2768,"Resist":6700,"TacMit":7458,"Vitality":3095} | {"Vitality": 1879347271, "Might": 1879211573, "TacMit": 1879215079, "Resist": 1879210165} | {"BASIC": 1} |
| 1879522562 | Unsettling Onyx Necklace Setting | Unsettling Onyx Necklace Setting | 1093069927-1090519044            | NECK | INCOMPARABLE | 555        | ESSENCE    | {"CritHit":16637,"TacMit":-6598}                            | {"CritHit": 1879211605, "TacMit": -1879215079}                                             | {}           |
|            |                                  |                                  |                                  |         |              |            |         |                                                            |                                                                                           |              |

## Progressions table preview

| id         | points                                                                                                                                                                                                                                                                                                                                                   |
|------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1879347271 | [[1.0, 2.0], [25.0, 6.0], [50.0, 12.0], [60.0, 18.0], [79.0, 38.0], [80.0, 45.0], [200.0, 142.0], [225.0, 189.0], [300.0, 208.0], [349.0, 284.0], [350.0, 328.0], [399.0, 353.0], [400.0, 404.0], [449.0, 530.0], [450.0, 612.0], [499.0, 1060.0], [500.0, 1220.0], [549.0, 2150.0], [550.0, 2460.0], [599.0, 4290.0], [600.0, 4920.0], [649.0, 8570.0]] |
|            |                                                                                                                                                                                                                                                                                                                                                          |
|            |                                                                                                                                                                                                                                                                                                                                                          |


The `items` table contains all the basic information we may need about an item. I save the original (with diacritics) item name for display purposes, as well as a normalized version computed as follows (thanks, StackOverflow!)
```
import unicodedata
''.join(c for c in unicodedata.normalize('NFD', item_dict['display_name']) if unicodedata.category(c) != 'Mn')
```
which will be used for searching the database. Important to note that the search term should **also** be normalized before giving it to the query, to cover for the cases where the user themselves inputs a name with diacritics, e.g. Anórien.
    
Furthermore, I save both 1/ calculated stats after interpolation at the item's base level, and 2/ the progression IDs themselves. This is important if we want to allow the users to work with items at arbitrary item levels, e.g. to plan their gearset around a juicy T3 drop (higher difficulty = higher item level, above the base one). Both columns in the database are JSON `BLOB`s because:
    
- it is easier to keep them as a dictionary in a single column rather than split into 19 separate columns, most of which will hold 0 for most items
- I had actually never worked with JSON in a DB before so it was fun to research what it could do. I did not expect to need to perform any operations on the JSON columns but it was nice to know that the flexibility and efficiency, should I need them, were there.
- turning the data in those columns to a Python object is one `json.loads()` call away.

Funnily, I did end up using the JSON columns. My naive way of parsing item stats was for each item to loop over its stats and then loop over the progressions XML file until the ID was found. This was taking ~15min to go through 149k items. Linear interpolation was handled by `numpy` because I was lazy and wanted quick results.

Subsequently I rewrote this step (also moving the interpolation to SQLite) as follows:
- processing the items only loops through their XML file and saves the output into an intermediary table, it does not deal with progressions at all on this stage. There may be an optimization path where I do not insert each item in the DB individually as it is processed, but rather wait and bulk insert them all when the loop is finished
- I take the unique progression IDs from the intermediary table and extract them from the XML file into the `progressions` table
- the interpolation SQLite script joins the two tables, performs the interpolation (explained below), saves the result into the final `items` table, and deletes the intermediary table

This change brought the runtime from ~15min down to 5-6min (4-5min for the items extraction, 1min for interpolation).

I know I will eventually need to abstract the interpolation to be able to serve recalculated item stats at the user's given item level, but this is a problem for future me.

How the interpolation works is as follows.

First, we explode each item from a single row to as many rows as stats it has.

```
CREATE TABLE progr_points_per_stat AS
select i.*, stats.key as stat, progs.points
from
items i
join
progressions progs
on 1 = 1
join json_each(i.progression_ids) stats
on stats.value = progs.id
```

 Next, each row (now representing a single stat) is again exploded into as many rows as tuples exist in the relevant stat progression.
 
 ```
 select ppps.*,
        json_extract(pt_vals.value, '$[0]') as x0,
        json_extract(pt_vals.value, '$[1]') as y0,
        lead(...) as x1, lead(...) as y1
 from progr_points_per_stat ppps, json_each(ppps.points) pt_vals
 ```
 
  We compute the next tuple via `lead` since we need it in the interpolation formula
  
  ```
  y0 + (base_level - x0) * (y1 - y0) / (x1 - x0)
  ```

  Finally, a simple filter `where base_level >= x0 and base_level < x1` gives us again as many rows as there are stats on the item. This will be packaged into a dictionary by calling `json_group_object()` to bring us back to a single row per item.

|     id     | display_name | base_level |   stat   |  x0  |  y0  |  x1  |   y1  | interpolated_val |
|:----------:|:------------:|:----------:|:--------:|:----:|:----:|:----:|:-----:|:--------:|
| 1879049579 | Balanin      | 50         | Might    | 50.0 | 18.0 | 79.0 | 53.0  | 18       |
| 1879049579 | Balanin      | 50         | Resist   | 50.0 | 90.0 | 79.0 | 270.0 | 90       |
| 1879049579 | Balanin      | 50         | Vitality | 50.0 | 7.0  | 60.0 | 10.0  | 7        |


Some items can have negative stats - see the second example under the "Items table preview" title above. In the XML file this is handled by a flag (OPERATOR=SUBSTRACT) attached to the specific stat. My first instinct was to carry it over as a separate column in my `items` table, thus duplicating the entire progression_ids column for the sake of saving the signs.

However, there were only a few hundred relevant cases of items with negative stat contributions, plus there is no real variety of operators - only plus and minus - to necessitate its own separate column. I decided it was easier to just save the prrogression ID with a negative sign and then handle this in the join and in the computation of the final stat value.

For the build pipeline, I saved my schemas in a `.sql` file as simple `CREATE TABLE` statements which are read and executed during DB set-up. Then

- I loop through the items XML file, apply filters, and write to SQLite
- I extract all progression IDs from SQLite with `json_each()`, deduplicate them, look them up in the progressions XML file, process them, and write them to SQLite
- I apply the linear interpolation as explained above. Some items' progressions are not linear, but array (i.e. the stat value sits on the index equal to the item's level) and those we skip since they are only a handful and they are pretty weird items - 6 versions of a lvl 55 shield, 3 each for light and heavy, and some strange cloaks which do not exist on the LotroWiki.

# Item icons

Having found the Lotro Companion GitHub repo, I quickly found where the item icons were [collected](https://github.com/LotroCompanion/lotro-icons). I expected I would simply need a way to download them or link to them (hurray for raw links in GitHub!) but curiously, an item icon in the item data XML file looks like this:
```
1090520031-1090519042-1090520032-1090526862
```
while all the item icons in the repo have names like this:
```
1090519041.png
```

Turns out, the repo holds the individual components of an item's image which are transparent `.png` files representing:
- an item-specific icon
- a rarity-specific border
- a black shadow in the shape of the item-specific icon
- a blue glow in the shape of the item-specific icon

For image manipulation (in my case combining multiple images into one) I use the Python package `Pillow`. It can read either a physical file or a byte stream, so my pipeline ended up like so:
1. grab all the unique full icons (e.g. `1090520031-1090519042-1090520032-1090526862`) from the items database
2. split them up into their components and deduplicate the list
3. using ThreadPoolExecutor, parallelize the download of each component from the GitHub raw link - before this change, the icons pipeline used to take 30+ minutes, now it finishes in less than 2 minutes
4. start layering the components - the layering order was a bit of a trial-and-error until I stopped getting errors about incompatible channels and such.

With ThreadPoolExecutor I also stopped saving the image components to disk; we are looking at ~7k images of ~2KB each - nothing that can't fit into memory, so we can skip the disk I/O. This unlocked a funny problem, though - because `PIL.Image.open()` provides lazy loading, the currently processed image component would often be overlaid on top of the previously processed full image. A `.copy()` command solved this.

# Logging

For both pipelines, I save a `.log` with the reason why a certain item was not processed. DEBUG level logs (e.g. "processing item X out of XYZ") are streamed to the terminal only, INFO level logs (e.g. "starting processing of icons") and WARNING level logs (e.g. "inadmissible item" or "failed to download image") additionally go to the file.

It is important to note that when setting up a logger in a `.py` file as `logger = logging.getLogger(__name__)`, it should be referenced by its full module path if we are indeed calling the build script as a module. In my case I am calling it from the main project directory as
```
py -m build.build_pipeline
```
hence my itemsdb logger ends up being called `build.items_db.build_itemsdb`. If it was only called `build_itemsdb` then it would not match the actual logger name and the file will end up empty (ask me how I know...).

# CLI arguments

Given the number of times I wanted to process just a small number of items and icons to test something, I should have added CLI arguments much earlier:
- `py -m build.build_pipeline --items` to run only items pipeline
- `py -m build.build_pipeline --icons` to run only the icons pipeline. It reads from the `sqlite` db, so it only works on the items which have already been processed (duh)
- `py -m build.build_pipeline --items --items-count 100` to process only 100 items
- `py -m build.build_pipeline --items --items-count 100 --icons` to process only 100 items and their icons