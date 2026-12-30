{% assign day = page.name | split: '-' | first %}
{% assign data = site.data.case_studies.case_studies[day] %}

{% if data %}
<hr>
<h1>Case Studies</h1>
<ol>
  {% for file in data %}
    {% for case_study in site.pages %}
      {% assign folder = case_study.path | split: '/' | first %}
      {% if folder == "Case_Studies" and case_study.name == file %}
        <li><a href="{{ case_study.url | relative_url }}" target="case_study" aria-label="{{ case_study.title | escape }} (opens in a separate tab)">{{ case_study.title | escape }}</a></li>
      {% endif %}
    {% endfor %}
  {% endfor %}
</ol>
{% endif %}
