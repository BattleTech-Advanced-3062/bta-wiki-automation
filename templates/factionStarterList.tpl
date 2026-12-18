Note: Each start rolls once on each of the listed tables to fill out a starting roster of 'Mechs/Vehicles/BA. Some starts roll multiple times on the same table (e.g. Funsies/Primitive) which is why you might see a list mention the same table more than once.

Note: 'Mechs marked with an asterisk (*) are DLC exclusive and will not be included if you do not have the corresponding DLC.

== Faction Starts ==
{%- for entry in base_dict.values() %}
=== [[{{entry.faction_info.link}}|{{entry.faction_info.name}}]] ===

[[File:{{entry.faction_info.logo}}|link={{entry.faction_info.link}}|75px]]

'''Starting Planet:''' {{entry.starting_system}}

'''Starting Dropship:''' [[{{entry.dropship}}_Dropship|{{entry.dropship}}]]

{| cellpadding=5
{%- for t in entry.templates %}
{{ t }}
{%- endfor %}
|}
{%- endfor %}

== Theme Starts ==
{%- for entry in theme_dict.values() %}
=== {{entry.name}} ===
'''Starting Planet:''' {{entry.starting_system}}

'''Starting Dropship:''' [[{{entry.dropship}}_Dropship|{{entry.dropship}}]]
{| cellpadding=5
{%- for t in entry.templates %}
{{ t }}
{%- endfor %}
|}
{%- endfor %}