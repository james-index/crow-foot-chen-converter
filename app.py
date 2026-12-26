
import streamlit as st
from graphviz import Digraph
import math
import html

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Crow's Foot / UML Class to Chen Converter",
    page_icon="◇",
    layout="wide"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #101827;
    color: #E5EDF5;
}

.block-container {
    max-width: 1150px;
    padding-top: 5rem;
    padding-bottom: 3rem;
}

h1 {
    color: #F0F6FC !important;
    font-size: 2.8rem !important;
    font-weight: 750 !important;
}

h2, h3 {
    color: #55D6BE !important;
}

p, label {
    color: #E5EDF5 !important;
}

.subtitle {
    color: #9FB2C8;
    font-size: 1.1rem;
    margin-bottom: 2rem;
}

.project-credit {
    color: #55D6BE;
    font-size: 0.95rem;
    font-weight: 600;
    letter-spacing: 0.5px;
    margin-bottom: 0.5rem;
}

div[data-testid="stTextInput"] input,
div[data-testid="stTextArea"] textarea {
    background-color: #172436;
    color: #F0F6FC;
    border: 1px solid #35516A;
    border-radius: 8px;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background-color: #172436 !important;
    border-color: #35516A !important;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] span {
    color: #F0F6FC !important;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] svg {
    fill: #55D6BE !important;
}

.stButton > button {
    background-color: #55D6BE;
    color: #101827;
    font-weight: 700;
    border: none;
    border-radius: 8px;
    padding: 0.6rem 1.5rem;
}

.stButton > button:hover {
    background-color: #8AE8D5;
    color: #101827;
}

/* Responsive diagram container */

div[data-testid="stGraphvizChart"] {
    width: 100% !important;
    max-width: 100% !important;
    overflow-x: auto !important;
}

div[data-testid="stGraphvizChart"] svg {
    display: block !important;
    width: 100% !important;
    height: auto !important;
    max-width: 100% !important;
}

hr {
    border-color: #35516A;
}

/* Mobile layout */

@media (max-width: 768px) {
    .block-container {
        padding-top: 2rem;
        padding-left: 1rem;
        padding-right: 1rem;
    }

    h1 {
        font-size: 2rem !important;
    }
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="project-credit">'
    'James Lane and Madel Carinugan'
    '</div>',
    unsafe_allow_html=True
)

st.title("Crow's Foot / UML Class to Chen Converter")

st.markdown(
    '<div class="subtitle">'
    'Convert entity relationship models into Chen notation.'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# --------------------------------------------------
# ENTITY INPUT
# --------------------------------------------------

st.header("Crow's Foot / UML Class Input")

col1, col2 = st.columns(2)

with col1:

    st.subheader("Entity 1")

    entity_one = st.text_input(
        "Entity name",
        "STUDENT"
    )

    attributes_one = st.text_area(
        "Attributes (comma-separated)",
        "STU_LNAME, STU_FNAME, STU_INITIAL, STU_EMAIL, STU_PHONE"
    )

    st.caption(
        "Example: ID, NAME, EMAIL"
    )

    primary_key_one = st.text_input(
        "Primary key attribute",
        "STU_LNAME"
    )

    st.caption(
        "Enter one attribute exactly as it appears above. "
        "Capitalisation does not matter."
    )


with col2:

    st.subheader("Entity 2")

    entity_two = st.text_input(
        "Entity name",
        "COURSE"
    )

    attributes_two = st.text_area(
        "Attributes (comma-separated)",
        "CRS_CODE, CRS_NAME, CRS_CREDITS"
    )

    st.caption(
        "Example: CODE, TITLE, CREDITS"
    )

    primary_key_two = st.text_input(
        "Primary key attribute",
        "CRS_CODE"
    )

    st.caption(
        "Enter one attribute exactly as it appears above. "
        "Capitalisation does not matter."
    )


st.divider()


# --------------------------------------------------
# RELATIONSHIP INPUT
# --------------------------------------------------

st.header("Relationship")

relationship_name = st.text_input(
    "Relationship description",
    "ENROLS"
)

participation_options = {
    "Zero or one (0..1)": "0..1",
    "Exactly one (1..1)": "1..1",
    "Zero or many (0..N)": "0..N",
    "One or many (1..N)": "1..N"
}

st.subheader("Participation and cardinality")

col1, col2 = st.columns(2)

with col1:

    st.markdown("**At Entity 1 end**")

    entity_one_cardinality = st.selectbox(
        "How many Entity 1 instances can relate to one Entity 2?",
        list(participation_options.keys()),
        index=2
    )

with col2:

    st.markdown("**At Entity 2 end**")

    entity_two_cardinality = st.selectbox(
        "How many Entity 2 instances can relate to one Entity 1?",
        list(participation_options.keys()),
        index=2
    )


# --------------------------------------------------
# GENERATE CHEN DIAGRAM
# --------------------------------------------------

if st.button("Generate Chen Diagram"):

    if not entity_one.strip() or not entity_two.strip():

        st.error("Please enter both entity names.")

    elif entity_one.strip().upper() == entity_two.strip().upper():

        st.error("Please enter two different entity names.")

    elif not relationship_name.strip():

        st.error("Please enter a relationship description.")

    else:

        # Process attributes

        attributes_one_list = [
            item.strip()
            for item in attributes_one.split(",")
            if item.strip()
        ]

        attributes_two_list = [
            item.strip()
            for item in attributes_two.split(",")
            if item.strip()
        ]

        pk_one = primary_key_one.strip()
        pk_two = primary_key_two.strip()

        # Case-insensitive primary-key validation

        attributes_one_normalized = [
            item.casefold()
            for item in attributes_one_list
        ]

        attributes_two_normalized = [
            item.casefold()
            for item in attributes_two_list
        ]

        pk_one_normalized = pk_one.casefold()
        pk_two_normalized = pk_two.casefold()

        if not pk_one:

            st.error(
                f"Please enter a primary key for {entity_one.upper()}."
            )

        elif pk_one_normalized not in attributes_one_normalized:

            st.error(
                f"Primary key '{pk_one}' was not found in the attributes "
                f"for {entity_one.upper()}. Check the spelling or add "
                f"'{pk_one}' to the attributes list."
            )

        elif not pk_two:

            st.error(
                f"Please enter a primary key for {entity_two.upper()}."
            )

        elif pk_two_normalized not in attributes_two_normalized:

            st.error(
                f"Primary key '{pk_two}' was not found in the attributes "
                f"for {entity_two.upper()}. Check the spelling or add "
                f"'{pk_two}' to the attributes list."
            )

        else:

            # Get cardinality values

            left_card = participation_options[
                entity_one_cardinality
            ]

            right_card = participation_options[
                entity_two_cardinality
            ]

            # Graphviz cardinality shapes

            cardinality_shapes = {
                "0..1": "odottee",
                "1..1": "teetee",
                "0..N": "odotcrow",
                "1..N": "teecrow"
            }

            left_shape = cardinality_shapes[left_card]
            right_shape = cardinality_shapes[right_card]

            # Create diagram

            diagram = Digraph(
                "G",
                engine="neato",
                format="svg"
            )

            diagram.attr(
                layout="neato",
                bgcolor="#101827",
                overlap="false",
                splines="line",
                outputorder="edgesfirst",
                pad="0.6",
                label="CHEN MODEL",
                labelloc="t",
                fontsize="20",
                fontcolor="#55D6BE",
                fontname="Arial"
            )

            diagram.attr(
                "node",
                fontname="Arial",
                fontsize="12",
                fontcolor="#F0F6FC",
                color="#55D6BE",
                style="filled",
                fillcolor="#172436",
                penwidth="1.8",
                pin="true"
            )

            diagram.attr(
                "edge",
                color="#55D6BE",
                fontcolor="#F0F6FC",
                fontname="Arial",
                fontsize="11",
                penwidth="1.5",
                arrowhead="none",
                arrowtail="none"
            )

            # Entity positions

            diagram.node(
                "E1",
                entity_one.upper(),
                shape="box",
                pos="0,0!",
                width="1.6",
                height="0.65"
            )

            diagram.node(
                "E2",
                entity_two.upper(),
                shape="box",
                pos="7,0!",
                width="1.6",
                height="0.65"
            )

            # Relationship diamond

            diagram.node(
                "R",
                relationship_name.upper(),
                shape="diamond",
                pos="3.5,0!",
                width="1.6",
                height="0.9",
                fillcolor="#263D50"
            )

            # Relationship connections and cardinality

            diagram.edge(
                "E1",
                "R",
                dir="both",
                arrowtail=left_shape,
                arrowhead="none"
            )

            diagram.edge(
                "R",
                "E2",
                dir="both",
                arrowhead=right_shape,
                arrowtail="none"
            )

            # Attribute positioning

            def add_attributes(
                entity_id,
                attributes,
                primary_key,
                center_x
            ):

                total = len(attributes)

                if total == 0:
                    return

                radius = max(2.0, total * 0.35)

                for i, attribute in enumerate(attributes):

                    angle = 90 + i * (360 / total)
                    radians = math.radians(angle)

                    x = center_x + radius * math.cos(radians)
                    y = radius * math.sin(radians)

                    node_id = f"{entity_id}_A{i}"

                    if attribute.casefold() == primary_key.casefold():

                        label = (
                            f"<<U>{html.escape(attribute)}</U>>"
                        )

                    else:

                        label = html.escape(attribute)

                    diagram.node(
                        node_id,
                        label=label,
                        shape="ellipse",
                        pos=f"{x},{y}!",
                        fillcolor="#172436"
                    )

                    diagram.edge(
                        entity_id,
                        node_id
                    )

            # Add attributes

            add_attributes(
                "E1",
                attributes_one_list,
                pk_one,
                0
            )

            add_attributes(
                "E2",
                attributes_two_list,
                pk_two,
                7
            )

            # --------------------------------------------------
            # DISPLAY DIAGRAM
            # --------------------------------------------------

            st.divider()

            st.header("Generated Chen Diagram")

            st.graphviz_chart(
                diagram.source,
                width="stretch"
            )

            # --------------------------------------------------
            # DIAGRAM LEGEND
            # --------------------------------------------------

            st.subheader("Diagram legend")

            legend_col1, legend_col2 = st.columns(2)

            with legend_col1:

                st.markdown("""
                **Rectangle** — Entity

                **Diamond** — Relationship

                **Oval** — Attribute
                """)

            with legend_col2:

                st.markdown("""
                **Underlined attribute** — Primary key

                **Circle** — Optional participation

                **Crow's foot** — Multiple instances
                """)

            # --------------------------------------------------
            # SUCCESS NOTIFICATION
            # --------------------------------------------------

            st.markdown("""
            <div style="
                background-color: #172436;
                color: #55D6BE;
                border: 1px solid #55D6BE;
                border-radius: 10px;
                padding: 20px;
                margin-top: 20px;
                font-weight: 600;
            ">
                Chen diagram generated successfully.
            </div>
            """, unsafe_allow_html=True)

            # --------------------------------------------------
            # RELATIONSHIP SUMMARY
            # --------------------------------------------------

            st.subheader("Relationship summary")

            st.write(
                f"{entity_one.upper()} end: {left_card}"
            )

            st.write(
                f"{entity_two.upper()} end: {right_card}"
            )
