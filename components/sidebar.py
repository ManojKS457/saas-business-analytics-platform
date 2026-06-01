from streamlit_option_menu import option_menu

def sidebar_menu():

    with __import__("streamlit").sidebar:

        selected = option_menu(
            menu_title="Navigation",

            options=[
                "Dashboard",
                "Analytics",
                "Revenue",
                "Churn",
                "Forecast",
                "Reports",
                "Settings"
            ],

            icons=[
                "house",
                "bar-chart",
                "currency-dollar",
                "person-fill",
                "graph-up",
                "file-earmark",
                "gear"
            ],

            default_index=0
        )

    return selected