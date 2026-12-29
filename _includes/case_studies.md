{% assign day = page.name | split: '-' | first %}
{% assign data = site.data.case_studies.case_studies[day] %}

{% if data %}
<h1>Case Studies</h1>
{% endif %}

{% for file in data %}
  {% for case_study in site.case_studies %}
    {% assign cs_path = case_study.path | split: '/' | last %}
    {% if cs_path == file %}
{{ case_study.content }}
    {% endif %}
  {% endfor %}
{% endfor %}
