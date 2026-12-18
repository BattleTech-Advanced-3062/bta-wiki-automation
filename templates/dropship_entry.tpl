
= {{ name }} =

{{ description }}

== Images ==

[[File:{{ name }}.png]]

== Starting Data ==

'''Initial Mech Storage:''' {{ initial_mech_count}}

'''Maximum Mech Storage:''' {{ max_mech_count}}

'''Initial Vehicle Storage:''' {{ initial_vic_count}}

'''Maximum Vehicle Storage:''' {{ max_vic_count}}

'''Starting Maximum Deployment Tonnage:''' {{ base_deploy_tonnage}}

'''Upgraded Maxium Deployment Tonnage:''' {{ max_deploy_tonnage}}

'''Deployment Drop Slots:''' {{ slots }}

'''Initial MechWarrior Berths:''' {{ base_berths}}

'''Maximum MechWarrior Berths:''' {{ max_berths}}

'''Base Monthly Upkeep Cost:''' {{ upkeep_cost}} CBills

'''Purchase Price:''' {{ purchase_cost}} CBills

{{ asterisk }}

=== Ship History ===

{{ history }}

== Ship Upgrade Tree ==


{%- for category in upgrades %}
=== {{ category.name }} ===

{%- for system in category.systems %}
{| class="wikitable" 
|+ {{ system.name }}
|-
! Upgrade !! Details 
{%- for upgrade in system.upgrades %}
|-
| {{ upgrade.name }} || {{ upgrade.details }} 
{%- endfor %}
|}
{%- endfor %}

{%- endfor %}
