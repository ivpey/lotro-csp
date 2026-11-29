with
    progr_points_per_stat as (
        select i.*, stats.key as stat, progs.points
        from
        items_interm i
        join
        progressions progs
        on 1 = 1
        join json_each(i.progression_ids) stats
        on stats.value = progs.id
    ),
    break_down_points_to_rows as (
        select ppps.*,
               json_extract(pt_vals.value, '$[0]') as x0,
               json_extract(pt_vals.value, '$[1]') as y0,
               lead(json_extract(pt_vals.value, '$[0]')) over (partition by ppps.id, ppps.stat order by json_extract(pt_vals.value, '$[0]')) as x1,
               lead(json_extract(pt_vals.value, '$[1]')) over (partition by ppps.id, ppps.stat order by json_extract(pt_vals.value, '$[1]')) as y1
        from progr_points_per_stat ppps, json_each(ppps.points) pt_vals
    ),
    do_interpolation as (
        select a.*, cast(round(y0 + (base_level - x0) * (y1 - y0) / (x1 - x0), 0) as integer) as stat_val
        from break_down_points_to_rows a
        where base_level >= x0 and base_level < x1
    )
select id, display_name, name_normalized, icon, slot, quality, base_level, type,
       json_group_object(stat, stat_val) as stats_at_base_level,
       progression_ids, essence_slots
from do_interpolation
group by id, display_name