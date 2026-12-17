---
layout: page
title: "Nos services"
heading: "Nos services de rénovation"
seo_title: "Services de rénovation dans toute l'Île-de-France | M&B Rénovation"
description: "Les services de M&B Rénovation dans toute l'Île-de-France : électricité, plomberie, plâtrerie, carrelage, sols, peinture, menuiserie et rénovation complète."
permalink: /services/
---
**M&B Rénovation** intervient en rénovation intérieure tous corps d'état dans {{ site.company.area }}. Découvrez chacun de nos métiers :

{% for s in site.services -%}
- [{{ s.title }}]({{ s.url }})
{% endfor %}

Pour un devis gratuit, contactez-nous sur [WhatsApp](https://wa.me/33753306559), au [{{ site.company.phone }}](tel:{{ site.company.phone_raw }}) ou par e-mail à [{{ site.company.email }}](mailto:{{ site.company.email }}).
