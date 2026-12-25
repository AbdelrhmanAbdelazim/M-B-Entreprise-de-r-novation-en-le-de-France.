---
layout: page
title: "Zones d'intervention"
heading: "Nos zones d'intervention en Île-de-France"
seo_title: "Zones d'intervention – Rénovation en Île-de-France | M&B Rénovation"
description: "Villes où M&B Rénovation intervient pour vos travaux de rénovation dans toute l'Île-de-France : Paris (75), Hauts-de-Seine (92), Seine-Saint-Denis (93), Val-de-Marne (94), Seine-et-Marne (77), Yvelines (78), Essonne (91) et Val-d'Oise (95)."
permalink: /zones-intervention/
---
**M&B Rénovation** est basée à Paris 12e et intervient dans toute l'Île-de-France : Paris, Hauts-de-Seine, Seine-Saint-Denis, Val-de-Marne, Yvelines, Essonne, Seine-et-Marne et Val-d'Oise. Voici les villes pour lesquelles nous détaillons nos services.

## Par département

{% assign deps = site.departements | sort: "code" %}
{% for d in deps -%}
- [Rénovation {{ d.dans }}]({{ d.url }})
{% endfor %}

{% assign groupes = site.villes | group_by: "departement" | sort: "name" %}
{% for g in groupes %}
{%- assign dep = site.departements | where: "departement", g.name | first %}
## {% if dep %}[{{ g.name }}]({{ dep.url }}){% else %}{{ g.name }}{% endif %}

{% assign villes = g.items | sort: "ville" %}
{% for v in villes -%}
- [Rénovation à {{ v.ville }} ({{ v.code_postal }})]({{ v.url }})
{% endfor %}
{% endfor %}

Votre ville n'apparaît pas dans la liste ? Nous intervenons aussi ailleurs en Île-de-France : écrivez-nous sur [WhatsApp](https://wa.me/33753306559) ou à [{{ site.company.email }}](mailto:{{ site.company.email }}).

## Par situation, partout en Île-de-France

- [Logement classé F : que faire avant le 1er janvier 2028](/logement-classe-f-2028-ile-de-france/)
- [PPT et DPE collectif : travaux de copropriété pour syndics](/ppt-dpe-collectif-copropriete-ile-de-france/)
- [Salle de bain senior et MaPrimeAdapt'](/salle-de-bain-senior-maprimeadapt-ile-de-france/)
- [Fuite ou panne électrique la nuit : dépannage 24h/24](/fuite-panne-electrique-nuit-depannage-ile-de-france/)
- [Remise en état entre deux locataires](/remise-en-etat-location-ile-de-france/)
- [Rénovation après achat : par où commencer](/renovation-apres-achat-ile-de-france/)
