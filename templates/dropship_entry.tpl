
= {{ dropship.name }} =

<Description text of the ship class, probably custom written, there's nowhere specific to take this from in-game because I have nowhere in-game to put this kind of "this is what your ship is" text.>


== Images ==

{{ dropship.image }}

== Starting Data ==

Starting Data of the ship, taken from one of two sources: either the shipdef in UDS *or* taken from the events I wrote that detail all the ship data, example provided on Discord. Looks a little like this from the event files (please excuse the formatting, this is straight from JSON, this is for the Broadsword):

        \r\n\r\n<b><color=#F79232>Initial Mech and Vehicle Storage:</color></b> {{ dropship.initial_unit_count}}

        \r\n\r\n<b><color=#F79232>Maximum Mech and Vehicle Storage:</color></b> {{ dropship.max_unit_count}}

        \r\n\r\n<b><color=#F79232>Starting Maximum Deployment Tonnage:</color></b> {{ dropship.base_deploy_tonnage}}

        \r\n\r\n<b><color=#F79232>Upgraded Maxium Deployment Tonnage:</color></b> {{ dropship.max_deploy_tonnage}}

        \r\n\r\n<b><color=#F79232>Deployment Drop Slots:</color></b> {{ dropship.max_deploy_tonnage}}

        \r\n\r\n<b><color=#F79232>Initial MechWarrior Berths:</color></b> {{ dropship.base_berths}}

        \r\n\r\n<b><color=#F79232>Maximum MechWarrior Berths:</color></b> {{ dropship.max_berths}}

        \r\n\r\n<b><color=#F79232>Base Monthly Upkeep Cost:</color></b> {{ dropship.upkeep_cost}} CBills

        \r\n\r\n<b><color=#F79232>Purchase Price:</color></b> 1{{ dropship.purchase_cost}} CBills


== Ship Upgrade Tree ==

Ideally we'll have a section here that defines what each upgrade is for the ship. Text for these can come from Mods/UDS/shipUpgrades/[individual ship folders], they are all json files that are shipupgradedefs. The ``"Details"`` section is probably what matters the most, though also detailing what all the upgrade DOES in some way would be ideal. Most upgrades have Stats attached, such as this (from the Broadsword's crew berths 1 upgrade):

			"typeString" : "System.Int32",

			"name" : "UDS_ADDITIONAL_BERTHS",

			"value" : 2,

			"valueConstant" : ""

Reading these out for each upgrade would be ideal but possibly too cumbersome to deal with.


= Ending Thoughts =

This should get us most of the way done with the ships. Really it's a "this is what it looks like, these are the stats, these are the upgrades, go do a crime" situation.
