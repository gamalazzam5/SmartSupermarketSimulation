"""Generates SmartSupermarketSimulation.alp from this layout and the Java files in src/.

Usage:  python tools/generate_model.py
Re-running overwrites the .alp, so edits made inside AnyLogic are lost.
"""
import itertools
import re
import xml.dom.minidom as xml_check
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "SmartSupermarketSimulation.alp"
PKG = "smartsupermarket"
PML = "com.anylogic.libraries.processmodeling"

_ids = itertools.count(1790000000001)


def nid():
    return next(_ids)


def cd(text):
    assert "]]>" not in text
    return f"<![CDATA[{text}]]>"


def rgb(hex_colour):
    """#RRGGBB to the signed ARGB integer used by AnyLogic."""
    v = 0xFF000000 | int(hex_colour.lstrip("#"), 16)
    return v - (1 << 32)


def code_value(tag, code, unit_class=None, unit=None):
    if unit_class:
        return (f'<{tag} Class="CodeUnitValue"><Code>{cd(code)}</Code>'
                f'<Unit Class="{unit_class}">{cd(unit)}</Unit></{tag}>')
    return f'<{tag} Class="CodeValue"><Code>{cd(code)}</Code></{tag}>'


def head(name, x, y, public=True, presentation=True, label=False, eid=None):
    eid = eid or nid()
    return (f"<Id>{eid}</Id><Name>{cd(name)}</Name><X>{x}</X><Y>{y}</Y><Label><X>10</X><Y>0</Y></Label>"
            f"<PublicFlag>{str(public).lower()}</PublicFlag><PresentationFlag>{str(presentation).lower()}</PresentationFlag>"
            f"<ShowLabel>{str(label).lower()}</ShowLabel>")


# --------------------------------------------------------------------------- shapes
_names = itertools.count(1)


def auto(prefix):
    return f"{prefix}{next(_names)}"


def dyn(visible=None, xc=None, yc=None, replication=None):
    out = ""
    if replication:
        out += code_value("ReplicationCode", replication)
    if xc:
        out += f"<XCode>{cd(xc)}</XCode>"
    if yc:
        out += f"<YCode>{cd(yc)}</YCode>"
    if visible:
        out += f"<VisibleCode>{cd(visible)}</VisibleCode>"
    return out


def colour_tag(tag, colour):
    return f"<{tag}>{rgb(colour)}</{tag}>" if colour else f"<{tag}/>"


def rect(x, y, w, h, fill, line=None, radius=None, fill_code=None, width=1, **d):
    tag = "RoundedRectangle" if radius else "Rectangle"
    s = (f"<{tag}>{head(auto('rect'), x, y)}<DrawMode>SHAPE_DRAW_2D3D</DrawMode>{dyn(**d)}<Z>0</Z>"
         f"<LineWidth>{width}</LineWidth>{colour_tag('LineColor', line)}<LineMaterial>null</LineMaterial>"
         f"<LineStyle>SOLID</LineStyle><Width>{w}</Width><Height>{h}</Height><Rotation>0.0</Rotation>"
         f"{colour_tag('FillColor', fill)}")
    if fill_code:
        s += f"<FillColorCode>{cd(fill_code)}</FillColorCode>"
    s += "<FillMaterial>null</FillMaterial>"
    if radius:
        s += f"<ArcRadius>{radius}</ArcRadius>"
    return s + f"</{tag}>"


def oval(x, y, r, fill, line=None, fill_code=None, **d):
    s = (f"<Oval>{head(auto('oval'), x, y)}<DrawMode>SHAPE_DRAW_2D3D</DrawMode>{dyn(**d)}<Z>0</Z>"
         f"<LineWidth>1</LineWidth>{colour_tag('LineColor', line)}<LineMaterial>null</LineMaterial>"
         f"<LineStyle>SOLID</LineStyle><Circle>true</Circle><RadiusX>{r}</RadiusX><RadiusY>{r}</RadiusY>"
         f"<Rotation>0.0</Rotation>{colour_tag('FillColor', fill)}")
    if fill_code:
        s += f"<FillColorCode>{cd(fill_code)}</FillColorCode>"
    return s + "<FillMaterial>null</FillMaterial></Oval>"


def text(x, y, value, size=12, colour="#1F2937", bold=False, align="LEFT", code=None, color_code=None, **d):
    s = (f"<Text>{head(auto('text'), x, y)}<DrawMode>SHAPE_DRAW_2D3D</DrawMode>{dyn(**d)}<Z>0</Z>"
         f"<Rotation>0.0</Rotation><Color>{rgb(colour)}</Color>")
    if color_code:
        s += f"<ColorCode>{cd(color_code)}</ColorCode>"
    s += f"<Text>{cd(value)}</Text>"
    if code:
        s += f"<TextCode>{cd(code)}</TextCode>"
    return s + (f"<Font><Name>SansSerif</Name><Size>{size}</Size><Style>{1 if bold else 0}</Style></Font>"
                f"<Alignment>{align}</Alignment></Text>")


def control(kind, name, x, y, w, h, action, extended, enable=None, visible=None):
    basic = "<EmbeddedIcon>false</EmbeddedIcon>"
    if visible:
        basic += f"<VisibleCode>{cd(visible)}</VisibleCode>"
    basic += f"<Enabled>true</Enabled>"
    if enable:
        basic += f"<EnableExpression>{cd(enable)}</EnableExpression>"
    basic += f"<TextColor>{rgb('#111827')}</TextColor><ActionCode>{cd(action)}</ActionCode>"
    return (f'<Control Type="{kind}">{head(name, x, y)}<BasicProperties Width="{w}" Height="{h}">{basic}</BasicProperties>'
            f"<ExtendedProperties>{extended}</ExtendedProperties></Control>")


def button(x, y, w, h, label, action, enable=None):
    ext = f'<Font Name="SansSerif" Size="12" Style="1"/><LabelText>{cd(label)}</LabelText>'
    return control("Button", auto("button"), x, y, w, h, action, ext, enable=enable)


def slider(x, y, w, lo, hi, default, action):
    ext = (f"<DefaultValueCode>{cd(default)}</DefaultValueCode><MinValue>{cd(str(lo))}</MinValue>"
           f"<MaxValue>{cd(str(hi))}</MaxValue><Orientation>HORIZONTAL</Orientation>")
    return control("Slider", auto("slider"), x, y, w, 26, action, ext)


# --------------------------------------------------------------------------- charts
def chart_common(w, h, area, legend_size=24):
    ax, ay, aw, ah = area
    return (f"<EmbeddedIcon>false</EmbeddedIcon><Width>{w}</Width><Height>{h}</Height>"
            f"<BackgroundColor>{rgb('#FFFFFF')}</BackgroundColor><BorderColor>{rgb('#D1D5DB')}</BorderColor>"
            f"<ChartArea><XOffset>{ax}</XOffset><YOffset>{ay}</YOffset><Width>{aw}</Width><Height>{ah}</Height>"
            f"<BackgroundColor>{rgb('#FFFFFF')}</BackgroundColor><BorderColor>{rgb('#9CA3AF')}</BorderColor>"
            f"<GridColor>{rgb('#E5E7EB')}</GridColor></ChartArea>"
            f"<Legend><Place>SOUTH</Place><TextColor>{rgb('#374151')}</TextColor><Size>{legend_size}</Size></Legend>"
            f"<Labels><HorLabelsPosition>DEFAULT</HorLabelsPosition><VerLabelsPosition>DEFAULT</VerLabelsPosition>"
            f"<TextColor>{rgb('#374151')}</TextColor></Labels><ShowLegend>true</ShowLegend>")


def recurrence():
    return ("<AutoUpdate>true</AutoUpdate><OccurrenceAtTime>true</OccurrenceAtTime><OccurrenceDate>1783497600000</OccurrenceDate>"
            + code_value("OccurrenceTime", "0", "TimeUnits", "MINUTE")
            + code_value("RecurrenceCode", "5", "TimeUnits", "MINUTE"))


def time_plot(name, x, y, w, h, series, window="720"):
    """series: list of (title, dataset expression, colour)."""
    items = "".join(
        f"<DatasetExpression><Title>{cd(t)}</Title><Id>{nid()}</Id><Expression>{cd(e)}</Expression><Color>{rgb(c)}</Color>"
        f"<Expression2Flag>false</Expression2Flag><PointStyle>NONE</PointStyle><LineWidth>2.0</LineWidth></DatasetExpression>" for t, e, c in series)
    return (f"<TimePlot>{head(name, x, y)}<DrawMode>SHAPE_DRAW_2D</DrawMode>{recurrence()}"
            f"{chart_common(w, h, (50, 14, w - 70, h - 70))}"
            f"<VerScaleFromExpression>{cd('0')}</VerScaleFromExpression><VerScaleToExpression>{cd('100')}</VerScaleToExpression>"
            f"<VerScaleType>AUTO</VerScaleType><DrawLine>true</DrawLine><Interpolation>LINEAR</Interpolation>{items}"
            f"<TimeWindowExpression>{cd(window)}</TimeWindowExpression><SamplesToKeep>800</SamplesToKeep>"
            f"<FillAreaUnderLine>false</FillAreaUnderLine></TimePlot>")


def bar_chart(name, x, y, w, h, series, maximum=None, legend_size=40):
    """series: list of (title, value expression, colour)."""
    items = "".join(f"<DataItem><Id>{nid()}</Id><Title>{cd(t)}</Title><Expression>{cd(e)}</Expression><Color>{rgb(c)}</Color></DataItem>"
                    for t, e, c in series)
    scale = (f"<ScaleFromExpression>{cd('0')}</ScaleFromExpression><ScaleToExpression>{cd(maximum or '100')}</ScaleToExpression>"
             f"<ScaleType>{'FIXED' if maximum else 'AUTO'}</ScaleType>")
    return (f"<BarChart>{head(name, x, y)}<DrawMode>SHAPE_DRAW_2D</DrawMode>{recurrence()}"
            f"{chart_common(w, h, (50, 14, w - 70, h - 34 - legend_size), legend_size)}{items}"
            f"<Bars><Direction>UP</Direction><RelativeWidth>0.8</RelativeWidth></Bars>{scale}</BarChart>")


# --------------------------------------------------------------------------- elements
def variable(name, vtype, init, x, y):
    return (f'<Variable Class="PlainVariable">{head(name, x, y, public=False, label=True)}'
            f'<Properties SaveInSnapshot="true" Constant="false" AccessType="public" StaticVariable="false">'
            f"<Type>{cd(vtype)}</Type>{code_value('InitialValue', init) if init else ''}</Properties></Variable>")


PARAM_IDS = {}


def parameter(name, vtype, default, x, y, label):
    pid = nid()
    PARAM_IDS[name] = pid
    return (f'<Variable Class="Parameter">{head(name, x, y, public=False, label=True, eid=pid)}'
            f'<Properties SaveInSnapshot="true" ModificatorType="STATIC"><Type>{cd(vtype)}</Type>'
            f"<UnitType>{cd('NONE')}</UnitType><SdArray>false</SdArray>{code_value('DefaultValue', default)}"
            f"<ParameterEditor><Id>{nid()}</Id><Label>{cd(label)}</Label><EditorContolType>TEXT_BOX</EditorContolType>"
            f"</ParameterEditor></Properties></Variable>")


def function(name, return_type, args, body, x, y):
    params = "".join(f"<Parameter><Name>{cd(n)}</Name><Type>{cd(t)}</Type></Parameter>" for t, n in args)
    modifier = "VOID" if return_type == "void" else "RETURNS_VALUE"
    rtype = "double" if return_type == "void" else return_type
    return (f'<Function AccessType="public" StaticFunction="false"><ReturnModificator>{modifier}</ReturnModificator>'
            f"<ReturnType>{cd(rtype)}</ReturnType>{head(name, x, y, public=False, label=True)}{params}"
            f"<Body>{cd(body)}</Body></Function>")


def block(name, cls, x, y, params):
    """params: list of (name, code) or (name, code, unit)."""
    ps = ""
    for p in params:
        n, c = p[0], p[1]
        value = code_value("Value", c, "TimeUnits", p[2]) if len(p) > 2 else code_value("Value", c)
        ps += f"<Parameter><Name>{cd(n)}</Name>{value}</Parameter>"
    labelled = head(name, x, y, public=False, label=True).replace(
        "<Label><X>10</X><Y>0</Y></Label>", "<Label><X>-20</X><Y>-32</Y></Label>")
    return (f"<EmbeddedObject>{labelled}"
            f"<ActiveObjectClass><PackageName>{cd(PML)}</PackageName><ClassName>{cd(cls)}</ClassName></ActiveObjectClass>"
            f"<Parameters>{ps}</Parameters><ReplicationFlag>false</ReplicationFlag>"
            f"{code_value('Replication', '100')}<CollectionType>ARRAY_LIST_BASED</CollectionType>"
            f"<InitialLocationType>XYZ</InitialLocationType></EmbeddedObject>")


def population(name, cls, x, y, presentation_id):
    return (f"<EmbeddedObject>{head(name, x, y, public=False, label=True)}"
            f"<ActiveObjectClass><PackageName>{cd(PKG)}</PackageName><ClassName>{cd(cls)}</ClassName></ActiveObjectClass>"
            f"<PresentationId>{presentation_id}</PresentationId>"
            f"<Parameters/><ReplicationFlag>true</ReplicationFlag>{code_value('Replication', '0')}"
            f"<CollectionType>ARRAY_LIST_BASED</CollectionType><InEnvironment>true</InEnvironment>"
            f"<InitialLocationType>XYZ</InitialLocationType><InitializationType>SPECIFIED_NUMBER</InitializationType>"
            f"</EmbeddedObject>")


def connector(src, src_cls, dst, dst_cls, x, y, dx):
    def ref(tag, pkg, cls, item):
        return f"<{tag}><PackageName>{cd(pkg)}</PackageName><ClassName>{cd(cls)}</ClassName><ItemName>{cd(item)}</ItemName></{tag}>"

    return (f"<Connector>{head(auto('connector'), x, y, public=False)}"
            f"{ref('SourceEmbeddedObjectReference', PKG, 'Main', src)}{ref('SourceConnectableItemReference', PML, src_cls, 'out')}"
            f"{ref('TargetEmbeddedObjectReference', PKG, 'Main', dst)}{ref('TargetConnectableItemReference', PML, dst_cls, 'in')}"
            f"<Points><Point><X>0</X><Y>0</Y></Point><Point><X>{dx}</X><Y>0</Y></Point></Points></Connector>")


def view_area(name, title, x, y, w, h):
    return (f"<Area>{head(name, x, y, public=False)}<Title>{cd(title)}</Title>"
            f"<Width>{w}</Width><Height>{h}</Height></Area>")


def agent_class(name, cid, *, body="", variables="", functions="", events="", embedded="", connectors="",
                shapes="", areas="", startup="", imports="", extra=""):
    level = nid()
    parts = [f"<ActiveObjectClass><Id>{cid}</Id><Name>{cd(name)}</Name>"]
    if imports:
        parts.append(f"<Import>{cd(imports)}</Import>")
    if startup:
        parts.append(f"<StartupCode>{cd(startup)}</StartupCode>")
    if extra:
        parts.append(f"<AdditionalClassCode>{cd(extra)}</AdditionalClassCode>")
    parts.append(
        "<Generic>false</Generic><FlowChartsUsage>ENTITY</FlowChartsUsage><SamplesToKeep>100</SamplesToKeep>"
        "<LimitNumberOfArrayElements>false</LimitNumberOfArrayElements><ElementsLimitValue>100</ElementsLimitValue>"
        "<MakeDefaultViewArea>false</MakeDefaultViewArea><SceneGridColor/><SceneBackgroundColor/>"
        "<AgentProperties><EnvironmentDefinesInitialLocation>false</EnvironmentDefinesInitialLocation>"
        "<RotateAnimationTowardsMovement>false</RotateAnimationTowardsMovement><RotateAnimationVertically>false</RotateAnimationVertically>"
        f"{code_value('VelocityCode', '10', 'SpeedUnits', 'MPS')}"
        f"{code_value('PhysicalLength', '1', 'LengthUnits', 'METER')}{code_value('PhysicalWidth', '1', 'LengthUnits', 'METER')}"
        f"{code_value('PhysicalHeight', '1', 'LengthUnits', 'METER')}</AgentProperties>"
        "<EnvironmentProperties><EnableSteps>false</EnableSteps>"
        f"{code_value('StepDurationCode', '1.0', 'TimeUnits', 'SECOND')}<SpaceType>CONTINUOUS</SpaceType>"
        f"<WidthCode>{cd('1500')}</WidthCode><HeightCode>{cd('820')}</HeightCode><ZHeightCode>{cd('0')}</ZHeightCode>"
        f"<ColumnsCountCode>{cd('100')}</ColumnsCountCode><RowsCountCode>{cd('100')}</RowsCountCode>"
        "<NeigborhoodType>MOORE</NeigborhoodType><LayoutType>USER_DEF</LayoutType><NetworkType>USER_DEF</NetworkType>"
        f"<ConnectionsPerAgentCode>{cd('2')}</ConnectionsPerAgentCode><ConnectionsRangeCode>{cd('50')}</ConnectionsRangeCode>"
        f"<NeighborLinkFractionCode>{cd('0.95')}</NeighborLinkFractionCode><MCode>{cd('10')}</MCode></EnvironmentProperties>"
        f"<ScaleRuler>{head('scale', 0, -150, public=False, presentation=False)}<DrawMode>SHAPE_DRAW_2D3D</DrawMode>"
        "<Length>100</Length><Rotation>0</Rotation><ScaleType>BASED_ON_LENGTH</ScaleType><ModelLength>10</ModelLength>"
        "<LengthUnits>METER</LengthUnits><Scale>10</Scale><InheritedFromParentAgentType>true</InheritedFromParentAgentType></ScaleRuler>"
        f"<CurrentLevel>{level}</CurrentLevel><ConnectionsId>{nid()}</ConnectionsId>")
    if variables:
        parts.append(f"<Variables>{variables}</Variables>")
    if connectors:
        parts.append(f"<Connectors>{connectors}</Connectors>")
    if events:
        parts.append(f"<Events>{events}</Events>")
    if functions:
        parts.append(f"<Functions>{functions}</Functions>")
    if embedded:
        parts.append(f"<EmbeddedObjects>{embedded}</EmbeddedObjects>")
    parts.append(f"<Presentation><Level>{head('level', 0, 0, eid=level)}<DrawMode>SHAPE_DRAW_2D3D</DrawMode><Z>0</Z>"
                 f"<LevelVisibility>DIM_NON_CURRENT</LevelVisibility><Presentation>{shapes}</Presentation></Level></Presentation>")
    if areas:
        parts.append(f"<Areas>{areas}</Areas>")
    parts.append("</ActiveObjectClass>")
    return "".join(parts)


# --------------------------------------------------------------------------- layout
SECTIONS = [  # name, header colour, floor tint, product colour, customer colour
    ("Fruits & Vegetables", "#2E7D32", "#EAF5EA", "#F59E0B", "#2E7D32"),
    ("Dairy Products", "#1565C0", "#E8F1FB", "#93C5FD", "#1565C0"),
    ("Bakery", "#A15C14", "#FBF0E2", "#D69E5B", "#A15C14"),
    ("Beverages", "#00838F", "#E3F4F5", "#22B8CF", "#00838F"),
    ("Snacks & Groceries", "#8E24AA", "#F5EAF8", "#E879B9", "#8E24AA"),
]
SECTION_X, SECTION_STEP, SECTION_W, SECTION_Y = 30, 228, 214, 172
STATIONS = 8
STATION_X, STATION_STEP = 215, 112
STATION_FACTORS = [0.90, 1.00, 1.10, 0.95, 1.05, 1.00, 0.92, 1.08]
DASH_Y, LOGIC_Y = 900, 1800
CHART_COLOURS = ["#2563EB", "#0891B2", "#16A34A", "#CA8A04", "#EA580C", "#DC2626", "#9333EA", "#475569"]

KPIS = [  # title, Java expression, colour
    ("Total Customers Entered", "String.valueOf(stats().entered())", "#2563EB"),
    ("Customers Currently Inside", "String.valueOf(stats().inside())", "#0891B2"),
    ("Completed Checkout", "String.valueOf(stats().checkoutDone())", "#16A34A"),
    ("Avg Waiting Time (min)", 'String.format(java.util.Locale.US, "%.2f", stats().averageWait())', "#EA580C"),
    ("Avg Shopping Time (min)", 'String.format(java.util.Locale.US, "%.2f", stats().averageShopping())', "#CA8A04"),
    ("Avg Time in Store (min)", 'String.format(java.util.Locale.US, "%.2f", stats().averageTimeInStore())', "#9333EA"),
    ("Maximum Queue Length", "String.valueOf(stats().maxQueueLength(time()))", "#DC2626"),
    ("Cashier Utilization (%)", 'String.format(java.util.Locale.US, "%.1f", stats().averageUtilization(time()))', "#0F766E"),
    ("Total Served (left store)", "String.valueOf(stats().exited())", "#475569"),
]


def kpi_card(x, y, w, h, title, expr, colour):
    return (rect(x, y, w, h, "#FFFFFF", "#D1D5DB", radius=10) + rect(x, y + 8, 5, h - 16, colour)
            + text(x + 14, y + 8, title, 11, "#4B5563")
            + text(x + 14, y + 28, "0", 24, colour, bold=True, code=expr))


def title_bar(y, subtitle):
    s = rect(0, y, 1500, 48, "#14532D")
    s += text(18, y + 11, "Smart Supermarket Simulation System", 20, "#FFFFFF", bold=True)
    s += text(430, y + 16, subtitle, 13, "#BBF7D0")
    s += text(720, y + 15, "", 14, "#FFFFFF", bold=True,
              code='String.format(java.util.Locale.US, "Store time  %02d:%02d  of 12:00", (int) time() / 60, (int) time() % 60)')
    if y:  # the store view has these in its control bar
        s += button(920, y + 9, 66, 30, "Start", "getEngine().run();")
        s += button(992, y + 9, 70, 30, "Pause", "getEngine().pause();")
    s += button(1070, y + 9, 120, 30, "Store view", "viewStore.navigateTo();")
    s += button(1200, y + 9, 130, 30, "Dashboard", "viewDashboard.navigateTo();")
    s += button(1340, y + 9, 140, 30, "Process logic", "viewLogic.navigateTo();")
    return s


def control_bar():
    s = rect(0, 48, 1500, 72, "#F3F4F6", "#D1D5DB")
    s += button(14, 69, 80, 30, "Start", "getEngine().run();")
    s += button(100, 69, 80, 30, "Pause", "getEngine().pause();")
    s += button(186, 69, 80, 30, "Reset", "resetSimulation();")

    def labelled(x, label, lo, hi, default, action):
        return text(x, 56, "", 12, "#111827", bold=True, code=label) + slider(x, 82, 210, lo, hi, default, action)

    s += labelled(300, '"Cashiers: " + numCashiers', 1, STATIONS, "numCashiers", "setCashierCount((int) Math.round(value));")
    s += labelled(540, '"Arrivals: " + (int) Math.round(arrivalRatePerHour) + " per hour"', 1, 120,
                  "arrivalRatePerHour", "arrivalRatePerHour = Math.round(value);")
    s += labelled(780, '"Avg shopping: " + (int) Math.round(avgShoppingMinutes) + " min"', 1, 40,
                  "avgShoppingMinutes", "avgShoppingMinutes = Math.round(value);")
    s += labelled(1020, '"Avg checkout: " + String.format(java.util.Locale.US, "%.1f", avgCheckoutMinutes) + " min"', 1, 10,
                  "avgCheckoutMinutes", "avgCheckoutMinutes = Math.round(value * 2) / 2.0;")
    s += labelled(1260, '"Speed: " + speed + " sim min / sec"', 1, 60, "speed", "setSpeed((int) Math.round(value));")
    return s


def store_view():
    s = rect(0, 0, 1500, 830, "#FAFAF7")
    s += title_bar(0, "Live store view") + control_bar()
    s += rect(10, 128, 1166, 690, "#FDFCF8", "#6B7280", width=3)
    for i, (name, strong, tint, product, _) in enumerate(SECTIONS):
        x = SECTION_X + i * SECTION_STEP
        s += rect(x, 138, SECTION_W, 300, tint, strong, radius=8)
        s += rect(x, 138, SECTION_W, 28, strong, radius=8)
        s += text(x + SECTION_W // 2, 144, name, 13, "#FFFFFF", bold=True, align="CENTER")
        for k in range(3):  # shelf units; customers walk in the aisles between them
            sx = x + 14 + k * 76
            s += rect(sx, 182, 34, 232, "#A8886B", "#6D5240")
            for row in range(9):
                for col in range(2):
                    s += oval(sx + 10 + col * 14, 194 + row * 25, 5, product)
    s += text(593, 448, "SHOPPING AISLES  (customer colour = first section visited)", 12, "#6B7280", align="CENTER")

    s += rect(150, 478, 1000, 128, "#FFF7E6", "#E0A84E", radius=10)
    s += text(166, 484, "", 13, "#92400E", bold=True,
              code='"CHECKOUT QUEUE (shared, first come first served): " + stats().queueLength() + " waiting"')

    for i in range(STATIONS):
        x = STATION_X + i * STATION_STEP
        open_ = f"stats().isOpen({i})"
        colour = f"stationColor({i})"
        s += rect(x, 710, 86, 30, "#9CA3AF", "#374151", radius=6, fill_code=colour)
        s += text(x + 43, 718, f"C{i + 1}", 13, "#FFFFFF", bold=True, align="CENTER")
        # cashier: head and body behind the counter, only while the station is open
        s += oval(x + 43, 754, 8, "#F2C29B", "#7C4A25", visible=open_)
        s += rect(x + 32, 762, 22, 20, "#1F2937", radius=8, visible=open_)
        s += text(x + 43, 788, "", 11, "#374151", bold=True, align="CENTER",
                  code=f'!stats().isOpen({i}) ? "CLOSED" : stats().isBusy({i}) ? "BUSY" : "FREE"')
        s += text(x + 43, 802, "", 10, "#6B7280", align="CENTER",
                  code=f'String.format(java.util.Locale.US, "%.0f%% used", stats().utilization({i}, time()))', visible=open_)

    s += rect(20, 660, 120, 56, "#DCFCE7", "#15803D", radius=8, width=3)
    s += text(80, 668, "ENTRANCE", 14, "#14532D", bold=True, align="CENTER")
    s += text(80, 690, "", 12, "#14532D", align="CENTER", code='stats().entered() + " entered"')
    s += rect(1120, 660, 52, 90, "#FEE2E2", "#B91C1C", radius=8, width=3)
    s += text(1146, 670, "EXIT", 14, "#7F1D1D", bold=True, align="CENTER")
    s += text(1146, 700, "", 13, "#7F1D1D", bold=True, align="CENTER", code="String.valueOf(stats().exited())")

    # compact KPI panel
    for k, (t, e, c) in enumerate(KPIS):
        col, row = k % 2, k // 2
        s += kpi_card(1186 + col * 154, 128 + row * 76, 150, 70, t.replace("Customers ", ""), e, c)
    s += rect(1186, 510, 304, 308, "#FFFFFF", "#D1D5DB", radius=10)
    s += text(1200, 520, "Legend", 13, "#111827", bold=True)
    for k, (name, _, _, _, person) in enumerate(SECTIONS):
        y = 550 + k * 24
        s += oval(1210, y + 6, 6, person) + text(1224, y, name, 12)
    for k, (label, colour) in enumerate([("Checkout free", "#16A34A"), ("Checkout busy", "#DC2626"),
                                         ("Checkout closed", "#9CA3AF")]):
        y = 682 + k * 24
        s += rect(1203, y, 14, 14, colour, radius=3) + text(1224, y, label, 12)
    s += text(1200, 770, "Every figure moving on the floor is one", 11, "#6B7280")
    s += text(1200, 786, "Customer agent of the running process.", 11, "#6B7280")
    return s


def dashboard_view():
    y0 = DASH_Y
    s = rect(0, y0, 1500, 830, "#F3F4F6") + title_bar(y0, "Performance dashboard")
    for k, (t, e, c) in enumerate(KPIS):
        s += kpi_card(10 + k * 165, y0 + 58, 160, 76, t.replace("Customers ", ""), e, c)

    def titled(x, y, label):
        return text(x, y, label, 13, "#111827", bold=True)

    s += titled(12, y0 + 146, "1. Customer arrivals (in the last 60 min)")
    s += time_plot("chartArrivals", 10, y0 + 166, 490, 270, [("Arrivals per hour", "dsArrivals", "#2563EB")])
    s += titled(512, y0 + 146, "2. Queue length (customers waiting)")
    s += time_plot("chartQueue", 505, y0 + 166, 490, 270, [("Waiting customers", "dsQueue", "#DC2626")])
    s += titled(1002, y0 + 146, "4. Average waiting time (min, running)")
    s += time_plot("chartWait", 1000, y0 + 166, 490, 270, [("Average wait", "dsWait", "#EA580C")])
    s += titled(12, y0 + 450, "3. Cashier utilization by station (%)")
    s += bar_chart("chartUtilization", 10, y0 + 470, 610, 300,
                   [(f"C{i + 1}", f"stats().utilization({i}, time())", CHART_COLOURS[i]) for i in range(STATIONS)],
                   maximum="100")
    s += titled(632, y0 + 450, "5. Customer throughput (cumulative)")
    s += time_plot("chartThroughput", 625, y0 + 470, 610, 300,
                   [("Entered", "dsEntered", "#94A3B8"), ("Completed checkout", "dsServed", "#16A34A")])

    s += rect(1245, y0 + 470, 245, 300, "#FFFFFF", "#D1D5DB", radius=10)
    s += text(1258, y0 + 480, "More statistics", 13, "#111827", bold=True)
    rows = [("Max waiting time (min)", 'String.format(java.util.Locale.US, "%.2f", stats().maxWait())'),
            ("Average queue length", 'String.format(java.util.Locale.US, "%.2f", stats().averageQueueLength(time()))'),
            ("Throughput (per hour)", 'String.format(java.util.Locale.US, "%.1f", stats().throughputPerHour(time()))'),
            ("Shopping now", "String.valueOf(shopping.size())"),
            ("Waiting now", "String.valueOf(stats().queueLength())"),
            ("At checkout now", "String.valueOf(stats().busyCount())"),
            ("Walking to exit", "String.valueOf(leaving.size())"),
            ("Consistency errors", "String.valueOf(consistencyErrors)")]
    for k, (label, expr) in enumerate(rows):
        y = y0 + 508 + k * 32
        s += text(1258, y, label, 11, "#6B7280") + text(1478, y - 2, "0", 14, "#111827", bold=True, align="RIGHT", code=expr)
    s += text(12, y0 + 788, "All values are read from the running simulation. Waiting time = checkout start - queue entry. "
              "Utilization = busy time / open time x 100. Time in store = exit time - arrival time.", 11, "#6B7280")
    return s


def logic_view():
    y0 = LOGIC_Y
    s = rect(0, y0, 1500, 830, "#FFFFFF") + title_bar(y0, "Process Modeling Library flowchart")
    s += text(60, y0 + 90, "Entrance  >  Shopping  >  Checkout queue  >  Cashier service  >  Release cashier  >  Walk out  >  Exit",
              15, "#111827", bold=True)
    s += text(60, y0 + 300, "Model parameters, state and functions are listed below.", 12, "#6B7280")
    return s


# --------------------------------------------------------------------------- Main agent
def java_array(values):
    return "{" + ", ".join(values) + "}"


MAIN_EXTRA = f"""
public static final int MAX_STATIONS = {STATIONS};
/** Relative speed of each cashier (1.0 = average); larger is slower. */
public static final double[] STATION_FACTOR = {java_array(f"{v:.2f}" for v in STATION_FACTORS)};
public static final String[] SECTION_NAMES = {java_array(f'"{s[0]}"' for s in SECTIONS)};
private static final int[] SECTION_COLORS = {java_array(f"0x{s[4][1:]}" for s in SECTIONS)};
private static final long serialVersionUID = 1L;
"""


def main_functions():
    x, y = 60, LOGIC_Y + 520
    n = itertools.count()

    def f(name, rtype, args, body):
        k = next(n)
        return function(name, rtype, args, body.strip("\n"), x + 200 * (k // 6), y + 30 * (k % 6))

    return "".join([
        f("stats", "StoreStats", [], """
if (storeStats == null)
	storeStats = new StoreStats(MAX_STATIONS, numCashiers);
return storeStats;"""),
        f("demand", "DemandGenerator", [], """
if (demandGenerator == null)
	demandGenerator = new DemandGenerator(randomSeed);
return demandGenerator;"""),
        f("customerArrives", "void", [("Customer", "c")], f"""
c.customerId = ++lastCustomerId;
c.arrivalTime = time();
c.numberOfItems = demand().nextItems(avgItems);
c.route = demand().nextSections(SECTION_NAMES.length);
c.shoppingCategory = SECTION_NAMES[c.route[0]];
c.shoppingTime = demand().nextShoppingTime(avgShoppingMinutes);
c.checkoutFactor = demand().nextCheckoutFactor();
c.color = new Color(SECTION_COLORS[c.route[0]]);
c.state = "Shopping";
c.jumpTo(80, 650);
stats().customerEntered(time());
recentArrivals.add(time());"""),
        f("walkToShelf", "void", [("Customer", "c")], f"""
double legTime = c.shoppingTime / c.route.length;
int leg = Math.min((int) ((time() - c.arrivalTime) / legTime), c.route.length - 1);
if (leg == c.currentLeg)
	return;
c.currentLeg = leg;
// aisle position inside the section; spread by customer number so people do not overlap
double x = {SECTION_X} + c.route[leg] * {SECTION_STEP} + 62 + (c.customerId % 2) * 76 + (c.customerId % 5) * 3 - 6;
double y = 195 + (c.customerId * 37 + leg * 71) % 210;
c.moveToInTime(x, y, Math.max(0.01, Math.min(1.5, 0.5 * legTime)));"""),
        f("joinQueue", "void", [("Customer", "c")], """
c.state = "Waiting";
c.queueEntryTime = time();
stats().joinedQueue(time(), time() - c.arrivalTime);
waiting.add(c);
arrangeQueue();"""),
        f("arrangeQueue", "void", [], """
// snake-shaped line, 27 places per row; the head of the queue is at the lower left
for (int k = 0; k < waiting.size(); k++) {
	int place = Math.min(k, 107);
	int row = place / 27;
	int col = row % 2 == 0 ? place % 27 : 26 - place % 27;
	waiting.get(k).moveToInTime(180 + col * 35.5, 588 - row * 24, 0.2);
}"""),
        f("startCheckout", "void", [("Customer", "c")], f"""
waiting.remove(c);
c.waitingTime = time() - c.queueEntryTime;
c.station = stats().startService(time(), c.waitingTime);
c.checkoutTime = DemandGenerator.checkoutTime(avgCheckoutMinutes, c.checkoutFactor,
		c.numberOfItems, avgItems, STATION_FACTOR[c.station]);
c.state = "Checkout";
c.moveToInTime({STATION_X} + c.station * {STATION_STEP} + 43, 692, Math.max(0.01, Math.min(0.3, c.checkoutTime)));
arrangeQueue();"""),
        f("finishCheckout", "void", [("Customer", "c")], """
stats().finishService(time(), c.station);"""),
        f("walkOut", "void", [("Customer", "c")], """
c.state = "Leaving";
c.moveToInTime(1146, 692, 0.5);"""),
        f("customerLeaves", "void", [("Customer", "c")], """
c.state = "Exited";
c.totalTimeInStore = time() - c.arrivalTime;
stats().customerExited(time(), c.totalTimeInStore);"""),
        f("tick", "void", [], """
for (Customer c : customers)
	if ("Shopping".equals(c.state))
		walkToShelf(c);
if (time() >= nextSampleTime - 1e-9) {
	sample();
	nextSampleTime += 1;
}"""),
        f("sample", "void", [], """
while (!recentArrivals.isEmpty() && recentArrivals.peek() <= time() - 60)
	recentArrivals.poll();
dsArrivals.add(time(), recentArrivals.size());
dsQueue.add(time(), stats().queueLength());
dsWait.add(time(), stats().averageWait());
dsEntered.add(time(), stats().entered());
dsServed.add(time(), stats().checkoutDone());
checkConsistency();"""),
        f("checkConsistency", "void", [], """
// compares the statistics with what the flowchart blocks actually hold
StoreStats s = stats();
int inBlocks = shopping.size() + checkoutQueue.size() + checkoutService.size() + leaving.size();
boolean ok = source.count() == s.entered()
		&& exit.count() == s.exited()
		&& s.entered() == s.inside() + s.exited()
		&& inBlocks == s.inside()
		&& customers.size() == s.inside()
		&& checkoutQueue.size() == s.queueLength()
		&& checkoutService.size() == s.busyCount()
		&& s.checkoutDone() <= s.entered()
		&& s.averageUtilization(time()) <= 100.0000001;
consistencyChecks++;
if (!ok) {
	consistencyErrors++;
	traceln("Consistency error at t=" + time() + ": entered=" + s.entered() + " exited=" + s.exited()
			+ " inBlocks=" + inBlocks + " population=" + customers.size() + " queue=" + checkoutQueue.size()
			+ "/" + s.queueLength() + " busy=" + checkoutService.size() + "/" + s.busyCount());
}"""),
        f("setCashierCount", "void", [("int", "n")], """
numCashiers = Math.max(1, Math.min(MAX_STATIONS, n));
stats().setCashiers(time(), numCashiers);
cashiers.set_capacity(numCashiers);"""),
        f("stationColor", "Color", [("int", "i")], """
if (!stats().isOpen(i))
	return new Color(0x9CA3AF);
return new Color(stats().isBusy(i) ? 0xDC2626 : 0x16A34A);"""),
        f("setSpeed", "void", [("int", "minutesPerSecond")], """
speed = Math.max(1, minutesPerSecond);
getEngine().setRealTimeMode(true);
getEngine().setRealTimeScale(speed);"""),
        f("resetSimulation", "void", [], """
// Restart the whole experiment from time 0 with its default parameters, then show the new Main.
// A separate thread is needed because stop() destroys this agent.
final com.anylogic.engine.ExperimentSimulation<?> experiment = (com.anylogic.engine.ExperimentSimulation<?>) getExperiment();
final com.anylogic.engine.gui.IExperimentHost host = getExperimentHost();
new Thread(new Runnable() {
	public void run() {
		experiment.stop();
		experiment.run();
		host.setPresentable(experiment.getEngine().getRoot());
	}
}).start();"""),
        f("resultValues", "double[]", [], """
StoreStats s = stats();
double now = time();
return new double[] { s.entered(), s.checkoutDone(), s.exited(), s.inside(), s.queueLength(),
		s.averageWait(), s.maxWait(), s.averageQueueLength(now), s.maxQueueLength(now),
		s.averageUtilization(now), s.averageShopping(), s.averageTimeInStore(),
		s.throughputPerHour(now), consistencyErrors, consistencyChecks };"""),
    ])


RESULT_COLUMNS = ["Entered", "CompletedCheckout", "Exited", "UnservedAtEnd", "QueueAtEnd", "AvgWaitMin", "MaxWaitMin",
                  "AvgQueueLength", "MaxQueueLength", "AvgUtilizationPct", "AvgShoppingMin", "AvgTimeInStoreMin",
                  "ThroughputPerHour", "ConsistencyErrors", "ConsistencyChecks"]


def main_agent(cid):
    px, py = 60, LOGIC_Y + 330
    variables = "".join([
        parameter("numCashiers", "int", "3", px, py, "Number of cashiers"),
        parameter("arrivalRatePerHour", "double", "30", px, py + 30, "Customer arrivals per hour"),
        parameter("avgShoppingMinutes", "double", "12", px, py + 60, "Average shopping time (min)"),
        parameter("avgCheckoutMinutes", "double", "3", px, py + 90, "Average checkout time (min)"),
        parameter("avgItems", "double", "8", px, py + 120, "Average items per customer"),
        parameter("randomSeed", "long", "42", px, py + 150, "Random seed"),
        variable("storeStats", "StoreStats", None, px + 260, py),
        variable("demandGenerator", "DemandGenerator", None, px + 260, py + 30),
        variable("waiting", "java.util.ArrayList<Customer>", "new java.util.ArrayList<Customer>()", px + 260, py + 60),
        variable("recentArrivals", "java.util.ArrayDeque<Double>", "new java.util.ArrayDeque<Double>()", px + 260, py + 90),
        variable("lastCustomerId", "int", "0", px + 260, py + 120),
        variable("nextSampleTime", "double", "0", px + 260, py + 150),
        variable("consistencyChecks", "int", "0", px + 500, py),
        variable("consistencyErrors", "int", "0", px + 500, py + 30),
        variable("speed", "int", "4", px + 500, py + 60),
    ] + [variable(n, "DataSet", "new DataSet(800)", px + 740, py + 30 * k)
         for k, n in enumerate(["dsArrivals", "dsQueue", "dsWait", "dsEntered", "dsServed"])])

    by = LOGIC_Y + 190
    blocks = [
        ("source", "Source", 100, [("arrivalType", "self.INTERARRIVAL_TIME"),
                                   ("interarrivalTime", "demand().nextInterarrival(arrivalRatePerHour)", "MINUTE"),
                                   ("newEntity", "new Customer()"),
                                   ("addToCustomPopulation", "true"), ("population", "customers"),
                                   ("onExit", "customerArrives((Customer) agent);")]),
        ("shopping", "Delay", 260, [("delayTime", "((Customer) agent).shoppingTime", "MINUTE"),
                                    ("maximumCapacity", "true"),
                                    ("onEnter", "walkToShelf((Customer) agent);")]),
        ("checkoutQueue", "Seize", 420, [("seizeFromOnePool", "true"), ("resourcePool", "cashiers"),
                                         ("maximumCapacity", "true"),
                                         ("onEnter", "joinQueue((Customer) agent);"),
                                         ("onSeizeUnit", "startCheckout((Customer) agent);")]),
        ("checkoutService", "Delay", 580, [("delayTime", "((Customer) agent).checkoutTime", "MINUTE"),
                                           ("maximumCapacity", "true")]),
        ("releaseCashier", "Release", 740, [("onEnter", "finishCheckout((Customer) agent);")]),
        ("leaving", "Delay", 900, [("delayTime", "0.5", "MINUTE"), ("maximumCapacity", "true"),
                                   ("onEnter", "walkOut((Customer) agent);")]),
        ("exit", "Sink", 1060, [("onEnter", "customerLeaves((Customer) agent);")]),
    ]
    # Source and Sink ports sit 10 px higher than the others, so lower them to get straight connectors
    embedded = "".join(block(n, c, x, by + (10 if c in ("Source", "Sink") else 0), p) for n, c, x, p in blocks)
    embedded += block("cashiers", "ResourcePool", 480, LOGIC_Y + 260,
                      [("type", "self.RESOURCE_STATIC"), ("capacity", "numCashiers")])
    presentation_id = nid()
    embedded += population("customers", "Customer", 700, LOGIC_Y + 260, presentation_id)
    connectors = "".join(connector(a[0], a[1], b[0], b[1], a[2] + 20, by, b[2] - a[2] - 40)
                         for a, b in zip(blocks, blocks[1:]))

    events = (f"<Event>{head('animationTick', 700, LOGIC_Y + 292, public=False, label=True)}"
              f'<Properties TriggerType="timeout" Mode="cyclic">'
              f"{code_value('Timeout', '0.25', 'TimeUnits', 'MINUTE')}"
              f"<OccurrenceAtTime>true</OccurrenceAtTime><OccurrenceDate>1783497600000</OccurrenceDate>"
              f"{code_value('OccurrenceTime', '0', 'TimeUnits', 'MINUTE')}"
              f"{code_value('RecurrenceCode', '0.25', 'TimeUnits', 'MINUTE')}"
              f"<Action>{cd('tick();')}</Action></Properties></Event>")

    customers_shape = (f"<EmbeddedObjectPresentation>{head('customers_presentation', 0, 0, eid=presentation_id)}"
                       f"<DrawMode>SHAPE_DRAW_2D3D</DrawMode>"
                       f"<ActiveObjectClass><PackageName>{cd(PKG)}</PackageName><ClassName>{cd('Customer')}</ClassName></ActiveObjectClass>"
                       f"<EmbeddedObject><PackageName>{cd(PKG)}</PackageName><ClassName>{cd('Main')}</ClassName>"
                       f"<ItemName>{cd('customers')}</ItemName></EmbeddedObject></EmbeddedObjectPresentation>")

    shapes = store_view() + dashboard_view() + logic_view() + customers_shape
    areas = (view_area("viewStore", "Store view", 0, 0, 1500, 830)
             + view_area("viewDashboard", "Dashboard", 0, DASH_Y, 1500, 830)
             + view_area("viewLogic", "Process logic", 0, LOGIC_Y, 1500, 830))
    return agent_class("Main", cid, variables=variables, functions=main_functions(), events=events,
                       embedded=embedded, connectors=connectors, shapes=shapes, areas=areas,
                       startup=("// The animated experiment always starts paced, also after Reset from fast-forward mode.\n"
                                "// Parameter Variation experiments keep running at full speed.\n"
                                "if (getExperiment() instanceof com.anylogic.engine.ExperimentSimulation)\n"
                                "\tsetSpeed(speed);"),
                       imports="import java.awt.Color;", extra=MAIN_EXTRA)


def customer_agent(cid):
    variables = "".join(variable(n, t, i, 50, 60 + 28 * k) for k, (n, t, i) in enumerate([
        ("customerId", "int", None), ("arrivalTime", "double", None), ("shoppingTime", "double", None),
        ("checkoutTime", "double", None), ("totalTimeInStore", "double", None), ("waitingTime", "double", None),
        ("numberOfItems", "int", None), ("shoppingCategory", "String", None), ("state", "String", '"Created"'),
        ("route", "int[]", "new int[] { 0 }"), ("currentLeg", "int", "-1"), ("checkoutFactor", "double", "1"),
        ("queueEntryTime", "double", None), ("station", "int", "-1"), ("color", "java.awt.Color", "java.awt.Color.GRAY"),
    ]))
    # a small person, drawn around the agent's location
    shapes = (oval(0, -8, 4.5, "#F2C29B", "#5B3A21")
              + rect(-6, -4, 12, 13, "#6B7280", "#111827", radius=7, fill_code="color")
              + rect(-4, 9, 3, 5, "#111827") + rect(1, 9, 3, 5, "#111827"))
    return agent_class("Customer", cid, variables=variables, shapes=shapes,
                       extra="private static final long serialVersionUID = 1L;")


# --------------------------------------------------------------------------- experiments
def model_time(stop):
    return (f"<ModelTimeProperties><StopOption>{cd('Stop at specified time')}</StopOption>"
            f"<InitialDate>{cd('1783497600000')}</InitialDate><InitialTime>{cd('0.0')}</InitialTime>"
            f"<FinalDate>{cd('1783540800000')}</FinalDate><FinalTime>{cd(str(stop))}</FinalTime></ModelTimeProperties>")


def experiment_head(tag, name, main_id, extra_code="", imports="", seed="1"):
    s = (f'<{tag} ActiveObjectClassId="{main_id}"><Id>{nid()}</Id><Name>{cd(name)}</Name>')
    if imports:
        s += f"<Import>{cd(imports)}</Import>"
    if extra_code:
        s += f"<AdditionalClassCode>{cd(extra_code)}</AdditionalClassCode>"
    return s + (f"<CommandLineArguments>{cd('')}</CommandLineArguments><MaximumMemory>1024</MaximumMemory>"
                f"<RandomNumberGenerationType>{cd('fixedSeed')}</RandomNumberGenerationType>"
                f"<CustomGeneratorCode>{cd('new Random()')}</CustomGeneratorCode><SeedValue>{cd(seed)}</SeedValue>"
                f"<SelectionModeForSimultaneousEvents>{cd('LIFO')}</SelectionModeForSimultaneousEvents>"
                f"<VmArgs>{cd('-Duser.language=en -Duser.country=US')}</VmArgs><LoadRootFromSnapshot>false</LoadRootFromSnapshot>")


def simulation_experiment(main_id):
    return (experiment_head("SimulationExperiment", "Simulation", main_id)
            + "<Presentation/><Parameters/>"
            + "<PresentationProperties><EnableZoomAndPanning>true</EnableZoomAndPanning>"
            + f"<ExecutionMode>{cd('realTimeScaled')}</ExecutionMode><Title>{cd('Smart Supermarket Simulation')}</Title>"
            + "<EnableDeveloperPanel>false</EnableDeveloperPanel><ShowDeveloperPanelOnStart>false</ShowDeveloperPanelOnStart>"
            + "<RealTimeScale>4.0</RealTimeScale></PresentationProperties>"
            + model_time(720) + "<BypassInitialScreen>true</BypassInitialScreen></SimulationExperiment>")


def param_variation(main_id, name, runs, values, after_run, after_all, shapes, extra_code):
    """values: parameter name -> Java expression of the run number `index`."""
    free = "".join(f"<FreeformParamValue><Id>{PARAM_IDS[p]}</Id>{code_value('Expression', e)}</FreeformParamValue>"
                   for p, e in values.items())
    return (experiment_head("ParamVariationExperiment", name, main_id, extra_code=extra_code)
            + f"<Presentation>{shapes}</Presentation>"
            + f"<AfterSimulationRunCode>{cd(after_run)}</AfterSimulationRunCode>"
            + f"<AfterExperimentCode>{cd(after_all)}</AfterExperimentCode>"
            + "<AllowParallelEvaluations>false</AllowParallelEvaluations>"
            + f"<UseFreeformParameters>true</UseFreeformParameters><NumberOfRuns>{runs}</NumberOfRuns>{free}"
            + "<PresentationProperties><EnableZoomAndPanning>true</EnableZoomAndPanning>"
            + "<EnableDeveloperPanel>false</EnableDeveloperPanel><ShowDeveloperPanelOnStart>false</ShowDeveloperPanelOnStart>"
            + f"<Title>{cd(name)}</Title></PresentationProperties>"
            + model_time(720) + "</ParamVariationExperiment>")


def csv_writer(file_name):
    return f"""
void writeLines(String fileName, java.util.List<String> lines) {{
	try {{
		java.nio.file.Files.write(java.nio.file.Paths.get(fileName), lines, java.nio.charset.StandardCharsets.UTF_8);
		traceln("Wrote " + new java.io.File(fileName).getAbsolutePath());
	}} catch (java.io.IOException e) {{
		throw new RuntimeException("Cannot write " + fileName, e);
	}}
}}

String csv(double[] v) {{
	StringBuilder b = new StringBuilder();
	for (double x : v)
		b.append(',').append(x == Math.rint(x) ? String.valueOf((long) x) : String.format(java.util.Locale.US, "%.4f", x));
	return b.toString();
}}
"""


def scenario_experiment(main_id):
    columns = ",".join(RESULT_COLUMNS)
    extra = f"""
public double[][] results = new double[Scenario.all().length * Scenario.REPLICATIONS][];
public int completedRuns;
{csv_writer('Scenario_Results.csv')}
/** Mean of one result column over the replications of a scenario that have finished. */
public double mean(int scenario, int column) {{
	double sum = 0;
	int n = 0;
	for (int r = 0; r < Scenario.REPLICATIONS; r++) {{
		double[] v = results[scenario * Scenario.REPLICATIONS + r];
		if (v != null) {{
			sum += v[column];
			n++;
		}}
	}}
	return n == 0 ? 0 : sum / n;
}}

public void saveResults() {{
	java.util.List<String> lines = new java.util.ArrayList<String>();
	lines.add("RowType,Scenario,Cashiers,ArrivalsPerHour,Seed,{columns}");
	Scenario[] all = Scenario.all();
	for (int run = 0; run < results.length; run++) {{
		Scenario s = Scenario.ofRun(run);
		if (results[run] != null)
			lines.add("run," + s.name + "," + s.cashiers + "," + (int) s.arrivalsPerHour + "," + Scenario.seedOf(run) + csv(results[run]));
	}}
	for (int i = 0; i < all.length; i++) {{
		double[] m = new double[{len(RESULT_COLUMNS)}];
		for (int c = 0; c < m.length; c++)
			m[c] = mean(i, c);
		lines.add("mean," + all[i].name + "," + all[i].cashiers + "," + (int) all[i].arrivalsPerHour + ",all" + csv(m));
	}}
	writeLines("Scenario_Results.csv", lines);
}}
"""
    c = {n: i for i, n in enumerate(RESULT_COLUMNS)}
    table_columns = [("Served", "CompletedCheckout", "%.1f"), ("Avg wait", "AvgWaitMin", "%.2f"),
                     ("Max wait", "MaxWaitMin", "%.2f"), ("Max queue", "MaxQueueLength", "%.1f"),
                     ("Utilization %", "AvgUtilizationPct", "%.1f"), ("Time in store", "AvgTimeInStoreMin", "%.2f"),
                     ("Unserved at end", "UnservedAtEnd", "%.1f")]
    shapes = rect(0, 0, 1200, 760, "#F9FAFB")
    shapes += text(20, 14, "Scenario comparison (Parameter Variation)", 20, "#14532D", bold=True)
    shapes += text(20, 44, "", 12, "#4B5563",
                   code='"Press the Run button below. Runs finished: " + completedRuns + " of " + results.length'
                        ' + "  (6 scenarios x 10 seeds, 12 hours each). Table = mean over the seeds."')
    shapes += rect(20, 70, 1160, 220, "#FFFFFF", "#D1D5DB", radius=8)
    shapes += text(34, 80, "Scenario", 12, "#111827", bold=True) + text(290, 80, "Cashiers / per hour", 12, "#111827", bold=True)
    for k, (title, _, _) in enumerate(table_columns):
        shapes += text(520 + k * 100, 80, title, 12, "#111827", bold=True, align="CENTER")
    for i in range(6):
        y = 110 + i * 28
        shapes += text(34, y, "", 12, code=f"Scenario.all()[{i}].name")
        shapes += text(290, y, "", 12, code=f'Scenario.all()[{i}].cashiers + " / " + (int) Scenario.all()[{i}].arrivalsPerHour')
        for k, (_, column, fmt) in enumerate(table_columns):
            shapes += text(520 + k * 100, y, "", 12, align="CENTER", code=f'String.format(java.util.Locale.US, "{fmt}", mean({i}, {c[column]}))')
    charts = [("Average waiting time (min)", "AvgWaitMin", None), ("Maximum queue length", "MaxQueueLength", None),
              ("Average cashier utilization (%)", "AvgUtilizationPct", "100"), ("Customers served", "CompletedCheckout", None)]
    for k, (title, column, maximum) in enumerate(charts):
        x, y = 20 + (k % 2) * 585, 300 + (k // 2) * 225
        shapes += text(x, y, title, 13, "#111827", bold=True)
        shapes += bar_chart(f"comparison{k}", x, y + 18, 575, 200,
                            [(f"S{i + 1}", f"mean({i}, {c[column]})", CHART_COLOURS[i]) for i in range(6)],
                            maximum=maximum, legend_size=24)
    return param_variation(
        main_id, "ScenarioComparison", 60,
        {"numCashiers": "Scenario.ofRun(index).cashiers",
         "arrivalRatePerHour": "Scenario.ofRun(index).arrivalsPerHour",
         "randomSeed": "Scenario.seedOf(index)"},
        "results[(int) (completedRuns)] = root.resultValues();\ncompletedRuns++;",
        "saveResults();", shapes, extra)


# validation runs: name, cashiers, arrivals per hour, seed
TESTS = [("T1 Zero demand", 3, 0, 42), ("T2 Very low demand", 3, 2, 42), ("T3 High demand", 3, 90, 42),
         ("T4a One cashier", 1, 30, 42), ("T4b Three cashiers", 3, 30, 42), ("T4c Five cashiers", 5, 30, 42),
         ("T6a Repeat of normal day", 3, 30, 42), ("T6b Repeat of normal day", 3, 30, 42)]


def validation_experiment(main_id):
    columns = ",".join(RESULT_COLUMNS)
    names = java_array(f'"{t[0]}"' for t in TESTS)
    extra = f"""
public static final String[] NAMES = {names};
public static final int[] CASHIERS = {java_array(str(t[1]) for t in TESTS)};
public static final double[] RATES = {java_array(str(t[2]) for t in TESTS)};
public static final long[] SEEDS = {java_array(str(t[3]) + "L" for t in TESTS)};
public double[][] results = new double[NAMES.length][];
public java.util.List<String> report = new java.util.ArrayList<String>();
public int completedRuns;
{csv_writer('Validation_Results.csv')}
private void check(String name, boolean ok) {{
	report.add((ok ? "PASS  " : "FAIL  ") + name);
}}

public void evaluate() {{
	// columns: 0 entered, 1 completed, 2 exited, 3 unserved, 4 queue at end, 5 avg wait, 6 max wait,
	// 7 avg queue, 8 max queue, 9 utilization, 10 shopping, 11 time in store, 12 throughput, 13 errors, 14 checks
	double[][] r = results;
	boolean conserved = true, ranges = true, consistent = true;
	for (double[] v : r) {{
		conserved &= v[0] == v[2] + v[3] && v[1] <= v[0] && v[2] <= v[1];
		ranges &= v[5] >= 0 && v[6] >= v[5] && v[9] >= 0 && v[9] <= 100;
		consistent &= v[13] == 0 && v[14] > 700;
	}}
	check("Entered = inside + exited, and completed <= entered, in every run", conserved);
	check("Waiting times and utilization are within valid ranges", ranges);
	check("Flowchart block counts match the statistics at every minute of every run", consistent);
	check("Zero demand: nobody enters and all averages are 0", r[0][0] == 0 && r[0][5] == 0 && r[0][9] == 0 && r[0][11] == 0);
	check("Very low demand: runs with almost no queue", r[1][0] > 0 && r[1][5] < 0.5);
	check("High demand: longer queue and wait than normal demand", r[2][8] > r[4][8] && r[2][5] > r[4][5]);
	check("Cashiers 1, 3, 5: waiting time does not increase", r[3][5] > r[4][5] && r[4][5] >= r[5][5]);
	check("Cashiers 1, 3, 5: utilization decreases", r[3][9] > r[4][9] && r[4][9] > r[5][9]);
	check("Same customers arrive whatever the number of cashiers", r[3][0] == r[4][0] && r[4][0] == r[5][0]);
	check("Repeated runs with the same seed give identical results", java.util.Arrays.equals(r[6], r[7]) && java.util.Arrays.equals(r[4], r[6]));

	java.util.List<String> lines = new java.util.ArrayList<String>();
	lines.add("Test,Cashiers,ArrivalsPerHour,Seed,{columns}");
	for (int i = 0; i < NAMES.length; i++)
		lines.add(NAMES[i] + "," + CASHIERS[i] + "," + (int) RATES[i] + "," + SEEDS[i] + csv(r[i]));
	writeLines("Validation_Results.csv", lines);
	writeLines("Validation_Report.txt", report);
}}
"""
    shapes = rect(0, 0, 1100, 640, "#F9FAFB")
    shapes += text(20, 14, "Validation tests", 20, "#14532D", bold=True)
    shapes += text(20, 44, "", 12, "#4B5563", code='"Press the Run button below. Runs finished: " + completedRuns + " of " + NAMES.length')
    for k, title in enumerate(["Run", "Entered", "Served", "Avg wait", "Max queue", "Utilization %"]):
        shapes += text(20 + (0 if k == 0 else 190 + k * 110), 80, title, 12, "#111827", bold=True)
    for i, t in enumerate(TESTS):
        y = 108 + i * 24
        shapes += text(20, y, t[0], 12)
        for k, col in enumerate([0, 1, 5, 8, 9]):
            shapes += text(320 + k * 110, y, "-", 12, code=f'results[{i}] == null ? "-" : String.format(java.util.Locale.US, "%.2f", results[{i}][{col}])')
    shapes += text(20, 330, "Results of the checks appear here after the last run.", 12, "#111827",
                   code='report.isEmpty() ? "Results of the checks appear here after the last run." : String.join("\\n", report)')
    return param_variation(
        main_id, "ValidationTests", len(TESTS),
        {"numCashiers": "new int[] " + java_array(str(t[1]) for t in TESTS) + "[index]",
         "arrivalRatePerHour": "new double[] " + java_array(str(t[2]) for t in TESTS) + "[index]",
         "randomSeed": "42L"},
        "results[completedRuns] = root.resultValues();\ncompletedRuns++;",
        "evaluate();", shapes, extra)


def run_configuration(main_id):
    return (f'<RunConfiguration ActiveObjectClassId="{main_id}"><Id>{nid()}</Id><Name>{cd("RunConfiguration")}</Name>'
            f"<MaximumMemory>1024</MaximumMemory>{model_time(720)}<AnimationProperties><StopNever>false</StopNever>"
            f"<ExecutionMode>{cd('realTimeScaled')}</ExecutionMode><RealTimeScale>4.0</RealTimeScale>"
            "<EnableZoomAndPanning>true</EnableZoomAndPanning><EnableDeveloperPanel>false</EnableDeveloperPanel>"
            "<ShowDeveloperPanelOnStart>false</ShowDeveloperPanelOnStart></AnimationProperties>"
            "<Inputs/><Outputs/></RunConfiguration>")


# --------------------------------------------------------------------------- model
def java_class(name):
    source = (ROOT / "src" / f"{name}.java").read_text(encoding="utf-8")
    return f"<JavaClass><Id>{nid()}</Id><Name>{cd(name)}</Name><Text>{cd(source)}</Text></JavaClass>"


def build():
    main_id, customer_id = nid(), nid()
    classes = main_agent(main_id) + customer_agent(customer_id)
    experiments = simulation_experiment(main_id) + scenario_experiment(main_id) + validation_experiment(main_id)
    javas = "".join(java_class(n) for n in ["StoreStats", "DemandGenerator", "Scenario"])
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<AnyLogicWorkspace WorkspaceVersion="1.9" AnyLogicVersion="8.9.10.202609231424" AlpVersion="8.9.10">'
        f"<Model><Id>{nid()}</Id><Name>{cd('SmartSupermarketSimulation')}</Name><EngineVersion>6</EngineVersion>"
        f"<JavaPackageName>{cd(PKG)}</JavaPackageName><ModelTimeUnit>{cd('Minute')}</ModelTimeUnit>"
        f"<ActiveObjectClasses>{classes}</ActiveObjectClasses>"
        "<DifferentialEquationsMethod>EULER</DifferentialEquationsMethod><MixedEquationsMethod>RK45_NEWTON</MixedEquationsMethod>"
        "<AlgebraicEquationsMethod>MODIFIED_NEWTON</AlgebraicEquationsMethod><AbsoluteAccuracy>1.0E-5</AbsoluteAccuracy>"
        "<FixedTimeStep>0.001</FixedTimeStep><RelativeAccuracy>1.0E-5</RelativeAccuracy><TimeAccuracy>1.0E-5</TimeAccuracy>"
        f"<Frame><Id>{nid()}</Id><Width>1500</Width><Height>830</Height></Frame>"
        f"<Database><Id>{nid()}</Id><Logging>false</Logging><AutoExport>false</AutoExport><ShutdownCompact>false</ShutdownCompact>"
        "<ImportSettings/><ExportSettings/></Database>"
        f"{run_configuration(main_id)}<Experiments>{experiments}</Experiments><JavaClasses>{javas}</JavaClasses>"
        f"<RequiredLibraryReference><LibraryName>{cd(PML)}</LibraryName>"
        "<VersionMajor>8</VersionMajor><VersionMinor>0</VersionMinor><VersionBuild>5</VersionBuild></RequiredLibraryReference>"
        "</Model><ConvertersApplied>"
        + "".join(f"<Uuid>{u}</Uuid>" for u in (ROOT / "tools" / "converters.txt").read_text().split())
        + "</ConvertersApplied></AnyLogicWorkspace>"
    )
    # indent for readability without touching CDATA contents
    # one element per line; never adds text next to CDATA, which would become part of the value
    xml = re.sub(r"(?<!\]\])>(?=<[A-Za-z])", ">\n", xml)
    xml_check.parseString(xml.encode("utf-8"))  # raises if not well formed
    OUT.write_text(xml, encoding="utf-8")
    print("wrote", OUT, OUT.stat().st_size, "bytes")


if __name__ == "__main__":
    build()
