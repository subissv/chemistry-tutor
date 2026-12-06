from drafter import *
from dataclasses import dataclass 
from bakery import assert_equal
import math 
from random import random
import matplotlib.pyplot as plt

set_website_title("Titration Simulation")
set_site_information(
    author = "Subiksha Srinivasan Vidya",
    description = "Interactive Titration Lab",
    sources = "Thanks to the Drafter docs",
    planning = [],
    links = ["https://github.com/subissv/chemistry-tutor"]
)

hide_debug_information()
set_website_framed(False)

@dataclass
class Sim_State:
    """
    Data class to hold the state of the titration simulation, including molarity, volume, pH, and animation count.

    Args:
        M1 (str): Molarity of the titrant
        V1 (str): Volume of the titrant added
        M2 (str): Molarity of the analyte
        V2 (str): Volume of the analyte
        pH (str): Current pH of the solution
        completed (bool): Flag indicating if the simulation is completed
        animation_count (int): Counter for the number of animations played
    """
    M1: str
    V1: str
    M2: str
    V2: str
    Vf: str
    pH: str
    completed: bool
    animation_count: int

@dataclass
class TitrationPoint:
    """
        Data class to hold a single point in the titration curve, including volume of titrant added and corresponding pH.
        Args:
            V1 (float): Volume of titrant added in mL
            pH (float): Corresponding pH value at that volume
    """
    V1: float
    pH: float

@dataclass
class State:
    """
        Data class to hold the overall state of the application, including user inputs for molarity and volume, simulation state, and titration data.
        Args:
            M1 (str): Molarity of the titrant
            V1 (str): Volume of the titrant added
            M2 (str): Molarity of the analyte
            V2 (str): Volume of the analyte
            simulation (Sim_State): State of the titration simulation
            titration_data (list[TitrationPoint]): List of points on the titration curve
    """
    M1: str
    V1: str
    M2: str
    V2: str
    simulation: Sim_State
    titration_data: list[TitrationPoint]



#verify if input is a number
def is_pos_num(num: str) -> bool:
    """
    Verifies if an input is a number 

    Args:
        num (str): the value the user inputs for the titration calculation 

    Result:
        bool: Returns a boolean value referring to if the input is a positive number or not 
    """
    try:
        val = float(num)
        return val >= 0
    except ValueError:
        return False
    
assert_equal(is_pos_num("12.34"), True)
assert_equal(is_pos_num("abc"), False)
assert_equal(is_pos_num("-12.34"), False)
assert_equal(is_pos_num("0.0"), True)

#convert string to numbers --> assuming only numbers were inputted
def str_to_num (M1: str, V1: str, M2: str, V2: str) -> list[float]:
    """
    Converts a set of string inputs into a list of floats

    Args:
        M1 (str): molarity one
        V1 (str): volume one in ml
        M2 (str): molarity two 
        V2 (str): volume two in ml

    Result:
        list[float]: Returns a list of floats corresponding to each input
    
    """
    values = [M1, V1, M2, V2]
    numbers = True
    
    for value in values:
        if not is_pos_num(value):
            numbers = False
            
    if numbers == False:
        return []
    else:
        for i, value in enumerate(values):
            values[i] = float(value)
        return values     
        
    
assert_equal(str_to_num("20", "40.0", "0.0", "190"), [20.0,40.0,0.0,190.0])
assert_equal(str_to_num("90.0", "40.0", "89.0", "190"), [90.0, 40.0, 89.0, 190.0])
assert_equal(str_to_num("0", "40.0", "0.0", "190"), [0.0,40.0,0.0,190.0])
assert_equal(str_to_num("k90", "40.0", "0.0", "190"), [])

#check if numbers are valid
def one_zero(values: list[float]) -> bool:
    """
    Checks if the inputs include valid numbers

    Args:
        values (list[float]): Includes values corresponding to M1V1 = M2V2

    Return:
        bool: Returns if the inputs are valid or not 
    """
    
    count_zero = 0
    count_pos = 0
    
    for value in values:
        if value == 0:
            count_zero += 1
        elif value > 0:
            count_pos += 1
            
    if count_zero > 1:
        return False
    
    elif count_pos > 3:
        return False
    
    else:
        return True

assert_equal(one_zero([20.0,40.0,0.0,190.0]), True)
assert_equal(one_zero([90.0, 40.0, 89.0, 190.0]), False)
assert_equal(one_zero([0.0,40.0,0.0,190.0]), False)

#does the actual calculation
def titration_calculations(values: list[float]) -> float:
    """ 
        Performs the M1V1 = M2V2 calculation to find the missing value based on the inputs provided. Assumes that one of the values is zero and the rest are positive numbers.

        Args:
            list[float]: A list of four floats corresponding to M1, V1, M2, and V2. One of these values should be zero, and the others should be positive numbers.
        
        Return:
            float: The calculated value based on the titration formula M1V1 = M2V2. If M1 or V1 is zero, it calculates the missing value using the other three values. If M2 or V2 is zero, it calculates the missing value using the other three values.
    
    """
    M1 = values[0]
    V1 = values[1]
    M2 = values[2]
    V2 = values[3]
    
    if (M1 * V1 == 0.0):
        if M1 == 0.0 :
            return (M2*V2) / V1
        elif V1 == 0.0:
            return (M2*V2) / M1
    
    elif (M2 * V2 == 0.0):
        if M2 == 0.0:
            return (M1*V1) / V2
        elif V2 == 0.0:
            return (M1*V1) / M2 

assert_equal(titration_calculations([90.0,10.0,0.0,10.0]),90.0)
assert_equal(titration_calculations([0.0,20.0,10.0,10.0]),5.0)
assert_equal(titration_calculations([90.0,0.0,10.0,10.0]),1.111111111111)
assert_equal(titration_calculations([90.0,10.0,10.0,0.0]),90.0)

#page displays that an input is invalid 
@route
def invalid_input(state: State) -> Page:
    """
        Display a page indicating that the user has provided invalid inputs for the titration calculation.
        Args:
            state (State): The current state of the application, including user inputs and simulation state.
        Return:
            Page: A page displaying an error message and instructions for valid inputs, along with a button
    """
    return Page(state,[
        Header("Invalid Inputs"),
        "Please enter valid positive numerical inputs \n",

        "Make sure inputs include: \n",
        
        "Three non-zero positive numbers \n",

        "One empty input value \n",
    
        Button("Titration Calculator", "titration_calculator", style_font_family = "Garamond")
        ])

#page displays home page
@route
def index(state: State) -> Page:
    """
        Display the home page and navigation options for the Chemistry Tutor
    
        Arg: 
            state (State): The current state of the application, including user inputs and simulation state.
    
        Return: 
            Page: A page displaying the title of the application and buttons to navigate to different sections, including "Intro to Titration", "Titration Calculator", "Titration Simulator", and "Graph Curve".
        """
    colored_box = Div(style_background_color = "lightblue", style_padding = "20px", style_border_radius = "5px", style_margin = "10px",)
    return Page(state, [
        colored_box,
        Div([Header("Titration Helper", style_font_family = "Garamond", style_text_align = "center", style_font_size = "30px", style_color = "Indigo"),]),
        Div([
            Row([
                    Button("Intro to Titration", "titration", style_font_family = "Garamond",style_padding = "15px",
                    style_background_color = "DarkSlateGray", style_border_radius = "2px"),

                    Button("Titration Calculator", "titration_calculator", style_font_family = "Garamond", style_padding = "15px",
                    style_background_color = "HotPink", style_border_radius = "2px"),
        
                    Button("Titration Simulator", "simulation", style_font_family = "Garamond",style_padding = "15px",
                    style_background_color = "Indigo", style_border_radius = "2px"),
            
                    Button("Graph Curve", "graph", style_font_family = "Garamond",style_padding = "15px",
                    style_background_color = "lightblue", style_border_radius = "2px")
            ])
        ])
        ])

@route
def titration(state: State) -> Page:
    """
        Display the "Intro to Titration" page, providing an overview of titration and its applications in chemistry.
        Args:
            state (State): The current state of the application, including user inputs and simulation state.
        Return:
            Page: A page displaying a header with the title "Working" and a button to navigate back to the home page.
    """
    return Page(state, [
        Row([
            Image("Intro1.png", width = "100%")
        ]),
        Row([
            Image("Intro2.png", width = "100%")
        ]),
        Row([
            Image("Intro3.png", width = "100%")
        ]),
        Button("Home", "index", style_font_family = "Garamond")
    ])

@route
def titration_calculator(state: State) -> Page:
    """
        Display the "Titration Calculator" page, allowing users to input known values for molarity and volume, and calculate the missing value using the titration formula M1V1 = M2V2.
        Args:
            state (State): The current state of the application, including user inputs and simulation state.
        Return:
            Page: A page displaying the titration calculator with input fields and a calculate button.
    """
    return Page(state, [
        Header("Titration Calculator", style_font_family = "Garamond"),
        "Enter your known values below. Leave the missing variable as 0.0. \n",

        Div([

            Div([
                "M1 (Molarity 1): ",
                TextBox("M1", state.M1, placeholder = "0.0",style_font_family = "Garamond", style_width = "114px")
            ]),

            Div([
                "V1 (Volume 1): ",
                TextBox("V1", state.V1, placeholder = "0.0",style_font_family = "Garamond", style_width = "114px")
            ])
        ]),

        Div([

            Div([
                "M2 (Molarity 2): ",
                TextBox("M2", state.M2, placeholder = "0.0",style_font_family = "Garamond", style_width = "114px")
            ]),

            Div([
                "V2 (Volume 2): ",
                TextBox("V2", state.V2, placeholder = "0.0",style_font_family = "Garamond", style_width = "114px")
            ])
        ]),


        "\n",

        Button("Calculate", "calculate", style_font_family = "Garamond"),
        Button("Home", "index", style_font_family = "Garamond")
    ])

@route
def calculate(state: State, M1: str, V1: str, M2: str, V2: str) -> Page:
    """
        Perform the titration calculation based on user inputs for molarity and volume, and display the calculated value or an error message if the inputs are invalid.
        Args:
            state (State): The current state of the application, including user inputs and simulation state.
            M1 (str): Molarity of the titrant
            V1 (str): Volume of the titrant added
            M2 (str): Molarity of the analyte
            V2 (str): Volume of the analyte
        Return:
            Page: A page displaying the calculated value based on the titration formula M1V1 = M2V2, or an error message if the inputs are invalid.
    """
    values = str_to_num(M1, V1, M2, V2)
    calculated_value = 0

    if values == []:
        return invalid_input(state)

    else:
        if one_zero(values) == False:
            return invalid_input(state)
        else:
            calculated_value = titration_calculations(values)

            return Page(state,[
                Header("Calculation Results", style_font_family = "Garamond"),
                "Your calculated value is: " + str(calculated_value),

                Button("Calculate Again", "titration_calculator", style_font_family = "Garamond"),

            ])

@route
def simulation_page(state: State) -> Page:
    """
        Display the "Titration Simulation" page, allowing users to interactively simulate a titration experiment by adding drops or 1 mL of titrant and observing the changes in pH and volume.
        Args:
            state (State): The current state of the application, including user inputs and simulation state.
        Return:
            Page: A page displaying the titration simulation with input fields for titrant and analyte, buttons to add drops or 1 mL of titrant, and a display of the current pH and volume of titrant added. The page also includes an image or video representing the titration process based on the current pH.
    """

    if float(state.simulation.pH) == 7.0:
        titration_image = Image("titration_equi.png", width = 250)

    elif float(state.simulation.pH) > 7.0:
        titration_image = Video(
                        "titration_pink.mp4",
                        width = 250,
                        autoplay = state.simulation.animation_count > 0,
                        loop = False,
                        muted = True,
                        controls = False
        
                    )
    else:
        titration_image = Video(
                        "titration_drop.mp4",
                        width = 250,
                        autoplay = state.simulation.animation_count > 0,
                        loop = False,
                        muted = True,
                        controls = False
        
                    )

    if state.simulation.completed:
        message = "The titration is complete. \n The equivalence point has been reached: " + str(state.simulation.Vf) + " mL of titrant was added to reach a pH of 7.0. \n The molarity of the analyte is: " + str(state.simulation.M2) + " M."

    else:
        message = "The titration is in progress"

    return Page(state,[

        Row(
            Div(Header("Titration Simulation"),

            Row("Titrant: ",SelectBox("Titrant", ["NaOH"], default_value= "NaOH", style_font_family = "Garamond" ) ),

            Row("Analyte: ",SelectBox("Analyte", ["HCl"], default_value= "HCl", style_font_family = "Garamond" ) ),
        
            Row("Indicator: ",SelectBox("Indicator", ["Phenol Red"], default_value= "Phenol Red", style_font_family = "Garamond" ) ),

            Row("Concentration of Titrant: ",
                TextBox("M1", state.simulation.M1, placeholder = "1.0", style_width = "114px", style_font_family = "Garamond") ),

            Row("Volume of Analyte: ",
                TextBox("V2", state.simulation.V2, placeholder = "100", style_width = "170px", style_font_family = "Garamond") ),

            Row(
                Div("Titrant Added: ",state.simulation.V1, style_padding = "10px",
                    style_background_color = "lightblue", style_border_radius = "2px", style_font_family = "Garamond"),

                Div("Current pH: ",state.simulation.pH, style_padding = "10px",
                    style_background_color = "lavender", style_border_radius = "2px", style_font_family = "Garamond")
                
                ),
        
        
            Row(
                Button("Add drop", "calculate_sim_drop", style_font_family = "Garamond"),
                Button("Add 1 mL", "calculate_sim_1ml", style_font_family = "Garamond"),
                Button("Graph Curve", "graph", style_font_family = "Garamond"),
                Button("Reset Simulation", "reset_simulation", style_font_family = "Garamond"),
                Button("Home", "index", style_font_family = "Garamond")
                )),
             
              
            titration_image,
            Row(message, style_font_family = "Garamond", style_font_size = "20px", style_text_align = "center")
        )
    ])


def convert_ml_to_L(ml: float) -> float:
    """
        Converts a volume in milliliters (mL) to liters (L).

        Args:
            ml (float): The volume in milliliters to be converted.

        Return:
            float: The equivalent volume in liters.
    """
    return ml/1000.0


def calculate_pH(values: list[float], state2: Sim_State) -> str: 
    """
        Calculates the pH of the solution based on the titration parameters provided in the values list. The function determines whether the titrant volume is less than, equal to, or greater than the equivalence point and calculates the pH accordingly.
        Args:
            values (list[float]): A list containing the molarity and volume of the titrant (M1, V1) and the molarity and volume of the analyte (M2, V2).
            state2 (Sim_State): The current state of the titration simulation, which will be updated with the calculated pH value.  
        Return:
            str: The calculated pH value as a string, which is also stored in the state2.pH attribute.
    """   
    M1 = values[0]
    #V1 is the volume of the titrant 
    V1 = values[1] 
    M2 = values[2]
    V2 = values[3]
    
    equi_volume_titrant = titration_calculations([M1,0,M2,V2])
    
    if V1 < equi_volume_titrant:
        mol_analyte = (M2 * convert_ml_to_L(V2))
        mol_titrant = (M1 * convert_ml_to_L(V1))
        total_volume = convert_ml_to_L(V2) + convert_ml_to_L(V1)
        
        #new molarity of the analyte        
        molarity_analyte = (mol_analyte - mol_titrant)/total_volume
        
        pH = round(-(math.log10(molarity_analyte)),3)
        
    elif V1 == equi_volume_titrant:
        pH = 7.000
        state2.Vf = V1
        state2.completed = True
    
    elif V1 > equi_volume_titrant:
        mol_analyte = (M2 * convert_ml_to_L(V2))
        mol_titrant = (M1 * convert_ml_to_L(V1))
        total_volume = convert_ml_to_L(V2) + convert_ml_to_L(V1)
        
        #new molarity of the analyte        
        molarity_titrant = (mol_titrant - mol_analyte)/total_volume
        
        pH = round(14.000 - (-(math.log10(molarity_titrant))), 3)
        
    state2.pH = str(pH)
""""
assert_equal(calculate_pH([0.2,10,0.1,50]),1.301)
assert_equal(calculate_pH([0.2,25,0.1,50]),7.000)
assert_equal(calculate_pH([0.2,30,0.1,50]),12.097) 
"""

def add_drop(state2: Sim_State) -> str:
    """
        Simulates the addition of a drop of titrant to the solution in the titration simulation. The function increments the volume of the titrant (V1) by 0.05 mL, recalculates the pH based on the updated volume, and updates the state of the simulation accordingly.

        Args:
            state2 (Sim_State): The current state of the titration simulation, which will be updated with the new volume and calculated pH value.

        Return:
            str: The updated volume of titrant (V1) as a string, which is also stored in the state2.V1 attribute.
    """
    state2.V1 =  format(float(state2.V1) + 0.05, ".2f")

    values = str_to_num(state2.M1, state2.V1, state2.M2, state2.V2)
    calculate_pH(values, state2)

def add_1ml(state2: Sim_State) -> str:
    """
        Simulates the addition of 1 mL of titrant to the solution in the titration simulation. The function increments the volume of the titrant (V1) by 1.0 mL, recalculates the pH based on the updated volume, and updates the state of the simulation accordingly.

        Args:
            state2 (Sim_State): The current state of the titration simulation, which will be updated with the new volume and calculated pH value.

        Return:
            str: The updated volume of titrant (V1) as a string, which is also stored in the state2.V1 attribute.
    """
    state2.V1 =  str(float(state2.V1) + 1.0)

    values = str_to_num(state2.M1, state2.V1, state2.M2, state2.V2)
    calculate_pH(values, state2)

""" 
assert_equal(add_1ml(Sim_State("0.0","0.0","10","10")), "1.0")
assert_equal(add_1ml(Sim_State("0.0","10.0","10","10")), "11.0")
assert_equal(add_1ml(Sim_State("0.0","12.0","10","10")), "13.0")
"""

@route
def simulation(state: State) -> Page:
    """
        Display the "Titration Simulation" page, allowing users to interactively simulate a titration experiment by adding drops or 1 mL of titrant and observing the changes in pH and volume.
        Args:
            state (State): The current state of the application, including user inputs and simulation state.
        Return:
            Page: A page displaying the titration simulation with input fields for titrant and analyte, buttons to add drops or 1 mL of titrant, and a display of the current pH and volume of titrant added. The page also includes an image or video representing the titration process based on the current pH.
    """
    return simulation_page(state)

@route
def calculate_sim_drop(state: State, M1: str, V2: str) -> Page:
       """
         Simulates the addition of a drop of titrant to the solution in the titration simulation. The function increments the volume of the titrant (V1) by 0.05 mL, recalculates the pH based on the updated volume, and updates the state of the simulation accordingly.
         Args:
                state (State): The current state of the application, including user inputs and simulation state.
                M1 (str): Molarity of the titrant
                V2 (str): Volume of the analyte
        Return:
            Page: A page displaying the updated titration simulation with the new volume of titrant added and the corresponding pH value. The page also includes an image or video representing the titration process based on the current pH.

       """
       state.simulation.M1 = M1
       state.simulation.V2 = V2

       add_drop(state.simulation)

       state.titration_data.append(
           TitrationPoint(
               float(state.simulation.V1),
               float(state.simulation.pH)
           )
       )

       state.simulation.animation_count += 1

       return simulation_page(state)

@route
def calculate_sim_1ml(state: State, M1: str, V2: str) -> Page:
       """
         Simulates the addition of 1 mL of titrant to the solution in the titration simulation. The function increments the volume of the titrant (V1) by 1.0 mL, recalculates the pH based on the updated volume, and updates the state of the simulation accordingly.
        Args:
            state (State): The current state of the application, including user inputs and simulation state.
            M1 (str): Molarity of the titrant
            V2 (str): Volume of the analyte
        Return:
            Page: A page displaying the updated titration simulation with the new volume of titrant added and the corresponding pH value. The page also includes an image or video representing the titration process based on the current pH.
       """
       state.simulation.M1 = M1
       state.simulation.V2 = V2

       add_1ml(state.simulation)
       state.titration_data.append(
            TitrationPoint(
                float(state.simulation.V1),
                float(state.simulation.pH)
                )
            )
       
       state.simulation.animation_count += 1

       return simulation_page(state)

@route
def graph(state: State) -> Page:
    """
        Display the "Graph Curve" page, showing the titration curve based on the data collected during the titration simulation. The graph plots the volume of titrant added (V1) against the corresponding pH values, allowing users to visualize the titration process and identify key points such as the equivalence point.
        Args:
            state (State): The current state of the application, including user inputs and simulation state.
        Return:
            Page: A page displaying the titration curve graph, with labeled axes for volume of titrant added and pH values. The page also includes buttons to navigate back to the simulation or home page.
    """

    V1_values = []
    pH_values = []

    for point in state.titration_data:
        V1_values.append(point.V1)
        pH_values.append(point.pH)


    plt.figure(figsize=(8, 5))

    plt.plot(V1_values, pH_values, marker='o', color='blue', label='Titration Curve',linestyle='-')
    plt.xlabel("Titration Curve (Volume of Titrant Added in mL)")
    plt.ylabel("pH")
    plt.title("Titration Curve")
    plt.legend()

    plt.ylim(0, 14)
    plt.xlim(left=0)

    plt.grid(True)  


    return Page(state, [
        Header("Graph Curve", style_font_family = "Garamond"),
        MatPlotLibPlot(),
        Button("Back to Simulation", "simulation", style_font_family = "Garamond"),
        Button("Home", "index", style_font_family = "Garamond")
    ])

@route
def reset_simulation(state: State) -> Page:
    """
        Resets the titration simulation to its initial state, clearing any added titrant and resetting the pH value. The function initializes the simulation state with default values for molarity, volume, and pH, and clears the titration data collected during the simulation.
        Args:
            state (State): The current state of the application, including user inputs and simulation state.
        Return:
            Page: A page displaying the reset titration simulation with default values for molarity, volume, and pH. The page also includes buttons to navigate back to the simulation or home page.
    """
    state.simulation = Sim_State("0.2", "0.0", "0.1", "50.0", "0.0", "0.0", False, 0)
    state.titration_data = [TitrationPoint(0.0, 0.0)]
    return simulation_page(state)

start_server(
    State(
        "0.0",
        "0.0",
        "0.0",
        "0.0",
        Sim_State("0.2", "0.0", "0.1", "50.0", "0.0", "0.0", False, 0),
        [TitrationPoint(0.0, 0.0)]
    )
)

#TODO: when the amount of titrant added passes 7ph then it can give the molarity of the analyte and 
# the volume of titrant added to reach that point, this shown in both the sim and graph
#TODO: way to randomize the molarity (M2) for simulation & fix where it is called
