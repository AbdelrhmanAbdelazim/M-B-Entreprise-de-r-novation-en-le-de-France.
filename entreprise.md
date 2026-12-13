---
layout: page
title: "L'entreprise"
heading: "L'entreprise M&B Rénovation"
seo_title: "L'entreprise M&B Rénovation – Identité légale et garanties"
description: "Présentation de M&B Rénovation, entreprise de rénovation à Paris créée en 2023 : identité légale (EI, SIRET, RNE, TVA), assurance professionnelle en renouvellement, attestation transmise avant signature."
permalink: /entreprise/
redirect_from:
  - /info/
image: /chantier-7.jpg
---
{%- assign c = site.company -%}

**{{ c.brand }}** est une entreprise de rénovation intérieure tous corps d'état, créée le {{ c.founding_date_fr }} à Paris. Nous intervenons à **{{ c.area }}** : électricité, plomberie, plâtrerie, carrelage, sols, peinture, menuiserie et rénovation complète.

Notre méthode : une visite technique offerte, un devis détaillé et transparent, un chantier protégé et nettoyé chaque jour, puis une livraison accompagnée des documents du chantier. **Assurance professionnelle : renouvellement en cours d'activation ; l'attestation à jour sera transmise avant signature, et aucun chantier soumis à la décennale ne sera ouvert sans attestation en vigueur.**

{% include webp-img.html key="chantier-7.jpg" alt="Pièce rénovée par M&B Rénovation à Paris : parquet neuf, murs repeints et placard intégré" sizes="(min-width: 820px) 740px, 92vw" %}

## Nos services

{% for s in site.services -%}
- [{{ s.title }}]({{ s.url }})
{% endfor %}

## Identité légale

| Marque | {{ c.brand }} |
| Exploitant | {{ c.legal_name }} – {{ c.legal_form }} |
| SIRET | {{ c.siret }} |
| Immatriculation | {{ c.registry }} |
| Code APE | {{ c.ape }} |
| TVA intracommunautaire | {{ c.vat }} |
| Adresse | {{ c.street }}, {{ c.postal_code }} {{ c.city }} |
| Date de création | {{ c.founding_date_fr }} |
| Zone d'intervention | {{ c.area }} |
| Horaires | {{ c.hours }} |
| Téléphone | [{{ c.phone }}](tel:{{ c.phone_raw }}) |
| E-mail | [{{ c.email }}](mailto:{{ c.email }}) |

Ces informations sont vérifiables sur la fiche officielle de l'entreprise : [Annuaire des Entreprises (data.gouv.fr)]({{ c.annuaire_url }}).

[Voir notre fiche Google]({{ site.social.google_business }}){:target="_blank" rel="noopener"}

## Nos garanties

{% if c.insurer != "" %}- **Assurance {{ c.insurance }}** auprès de {{ c.insurer }}, contrat n° {{ c.insurance_contract }}, couverture {{ c.insurance_coverage }}.
- **Garantie décennale** : les ouvrages réalisés sont couverts pendant 10 ans après réception des travaux. L'attestation est remise avec le devis et à la livraison.{% else %}- **Assurance professionnelle** : {{ c.insurance_status }}{% endif %}
- **Devis gratuit et détaillé**, sans engagement.
- **Médiateur de la consommation** : {{ c.mediator_short }} (adhésion valable jusqu'au {{ c.mediator_valid_until }}).

## Plaquette de présentation

Notre plaquette est en cours d'actualisation ; les informations d'assurance ci-dessus font foi. Téléchargez notre plaquette de présentation au format PDF (environ 380 Ko) : [Plaquette M&B Rénovation (PDF)](/plaquette.pdf){:target="_blank" rel="noopener"}

## Demander un devis

Visite technique offerte et devis détaillé gratuit sous 48h à Paris et en Île-de-France : [demander un devis](/#contact){:data-contact-type="devis"}, [appeler le {{ c.phone }}](tel:{{ c.phone_raw }}) ou [écrire sur WhatsApp](https://wa.me/{{ c.phone_raw | remove: '+' }}?text=Bonjour%20M%26B%20R%C3%A9novation%2C%20je%20viens%20du%20site%20maison-mb.fr%20(page%20entreprise)%20et%20je%20souhaite%20un%20devis.){:target="_blank" rel="noopener"}.
