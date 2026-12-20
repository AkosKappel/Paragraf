from paragraf.slovlex import parse_provisions, version_url

# Trimmed from the Copyright Act (185/2015), keeping Slov-Lex's markup.
HTML = """
<div class="paragraf Skupina " id="paragraf-5">
  <div class="paragrafOznacenie" id="paragraf-5.oznacenie">§ 5</div>
  <div class="odsek Skupina " id="paragraf-5.odsek-1">
    <div class="odsekOznacenie" id="paragraf-5.odsek-1.oznacenie"></div>
    <div class="text" id="paragraf-5.odsek-1.text">Za predmet autorského práva sa nepovažuje</div>
    <div class="pismeno Skupina " id="paragraf-5.odsek-1.pismeno-b">
      <div class="pismenoOznacenie" id="paragraf-5.odsek-1.pismeno-b.oznacenie">b)</div>
      <div class="text" id="paragraf-5.odsek-1.pismeno-b.text"> text právneho predpisu,
        technická norma,<a href="#poznamky.poznamka-2"><sup>2</sup>)</a>
        bez ohľadu na to, či spĺňajú podmienky podľa
        <a class="citacnyOdkazJednoduchy" href="#paragraf-3.odsek-1">§ 3 ods. 1</a>,
      </div>
    </div>
  </div>
</div>
<div class="paragraf Skupina " id="paragraf-12a">
  <div class="paragrafOznacenie" id="paragraf-12a.oznacenie">§ 12a</div>
  <div class="paragrafNadpis NADPIS" id="paragraf-12a.nadpis">Obchodne nedostupné dielo</div>
  <div class="odsek Skupina " id="paragraf-12a.odsek-1">
    <div class="odsekOznacenie" id="paragraf-12a.odsek-1.oznacenie">(1)</div>
    <div class="text" id="paragraf-12a.odsek-1.text">Prvý odsek.</div>
  </div>
  <div class="odsek Skupina " id="paragraf-12a.odsek-2">
    <div class="odsekOznacenie" id="paragraf-12a.odsek-2.oznacenie">(2)</div>
    <div class="text" id="paragraf-12a.odsek-2.text">Druhý odsek.</div>
  </div>
</div>
<div class="citat">
  <div class="paragraf Skupina " id="paragraf-626">
    <div class="paragrafOznacenie" id="paragraf-626.oznacenie">„§ 626</div>
    <div class="text">Quoted from the law this one amends, not a provision of its own.</div>
  </div>
</div>
"""


def test_parses_each_paragraf_with_label_heading_and_text():
    first, second = parse_provisions(HTML)

    assert (first.anchor, first.label, first.heading) == ("paragraf-5", "§ 5", "")
    assert first.text == (
        "Za predmet autorského práva sa nepovažuje b) text právneho predpisu, "
        "technická norma, bez ohľadu na to, či spĺňajú podmienky podľa § 3 ods. 1,"
    )
    assert (second.anchor, second.label, second.heading) == (
        "paragraf-12a",
        "§ 12a",
        "Obchodne nedostupné dielo",
    )
    assert second.text == "(1) Prvý odsek. (2) Druhý odsek."


def test_version_url():
    assert version_url("185/2015", "2026-09-01") == (
        "https://static.slov-lex.sk/static/SK/ZZ/2015/185/20260901.html"
    )
