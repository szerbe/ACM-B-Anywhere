import { useEffect, useRef, useState } from 'react';
import './App.css';
import BingMap from './map.jsx';

const locations = ["2nd Street", "Abbott Street", "Aberystwyth Place", "Wegmans", "650 Harry L Dr",
"Walmart Supercenter", "2 Gannett Dr",
"Price Chopper", "911 North St",
"ALDI", "560 Harry L Dr",
"Boscov's Binghamton", "11 Court St",
"DoubleTree by Hilton Hotel Binghamton", "225 Water St",
"Holiday Inn Binghamton Downtown", "2-8 Hawley St",
"Cracker Barrel Old Country Store", "876 Front St",
"The Cider Mill", "2 Nanticoke Ave",
"Jane's Diner", "591 Conklin Rd",
"Little Venice Restaurant", "111 Chenango St",
"Lost Dog Café & Lounge", "222 Water St",
"McCoy's Chophouse", "105 W Main St",
"Food & Fire BBQ - Taphouse", "560 Harry L Dr",
"Iron Agave", "60 Court St",
"Olive Garden", "1112 Vestal Pkwy E",
"Red Robin", "2545 Vestal Pkwy E",
"3j's Hair Salon", "3701 Vestal Pkwy E",
"Blazin Cuts Barbershop", "3 Main St",
"Dapper Rascal Studio", "60 Court St",
"Envy You Salon & Boutique", "125 Main St",
"Face's Barbershop", "117 Washington Ave",
"Five Star Variety Barbershop", "60 Glenwood Ave",
"Northside Automotive", "210 Oakdale Rd",
"Big E Tire & Auto Service", "2295 Vestal Pkwy E",
"Gault Chevrolet", "2507 North St",
"Botnick Chevrolet", "179 Front St",
"Target Vestal",
"Olum's Furniture & Appliance", "3701 Vestal Pkwy E", "Binghamton University", "Acre Place", "Adams Drive", "Adams Street", "Addison Court", "Adriance Road", "Afton Street", "Ahern Road", "Airport Road", "Aitchison Road", "Aldrich Avenue", "Alfred Street", "Alice Street", "Alida Avenue", "Allen Street", "Allendale Road", "Alpine Road", "Amsbry Street", "Andrews Avenue", "Angela Court", "Annette Avenue", "Aquinas Street", "Arbutus Lane", "Ardsley Road", "Armory Lane", "Arthur Street", "Asbury Avenue", "Asbury Court", "Athan Street", "Atherly Pk", "Audubon Avenue", "Avalon Road", "Avenue A", "Avenue B", "Avon Road", "Ayres Street", "Badger Road", "Baird Avenue", "Baker Road", "Balcom Avenue", "Baldwin Street", "Ball Avenue", "Ballard Street", "Baltimore Avenue", "Banford Road", "Barbara Avenue", "Barbara Lane", "Barlow Road", "Barney Court", "Barrier Road", "Barry Way", "Bartell Road", "Baxter Avenue", "Baxter Street", "Bayless Avenue", "Beacon Street", "Beckwith Avenue", "Bedford Street", "Beech Street", "Beechknoll Road", "Beers Road", "Beethoven Street", "Belair Drive", "Belden Street", "Belknap Avenue", "Bellaire Avenue", "Bellevue Avenue", "Bellevue Hts", "Bellview Road", "Beman Street", "Bennett Avenue", "Berlin Street", "Bernice Boulevard", "Berwick Avenue", "Beverly Place", "Bevier Court", "Bevier Street", "Bigelow Street", "Billata Drive", "Bingham Street", "Birch Street", "Birchwood Drive", "Bishop Road", "Blackstone Avenue", "Blanchard Avenue", "Bobs Boulevard", "Boland Road", "Bond Street", "Bonita Drive", "Booth Road", "Boulevard Terrace", "Bradley Street", "Brady Hill Road", "Brandywine Avenue", "Brandywine Street", "Brevity Court", "Briar Court", "Briarwood Road", "Brick Avenue", "Bridge Street", "Brigham Road", "Brigham Street", "Brinkman Road", "Brintnall Place", "Broad Acres Drive", "Broad Avenue", "Broad Street", "North", "Bromley Avenue", "Brook Avenue", "Brookfield Road", "Brooks Road", "Brookside Drive", "Brookside Road", "Brookvale Road", "Brookview Drive", "Broome Street", "Brotzman Road", "Brown Road", "Brown Street", "Brownell Avenue", "Brownson Street", "Buckley Road", "Burbank Avenue", "Burdick Road", "Burlington Street", "Burr Avenue", "Burton Avenue", "Bystrak Drive", "Calgary Lane", "Camden Road", "Campbell Road", "Campbell Road Court", "Canfield Road", "Capwell Avenue", "Carhart Avenue", "Carlton Street", "Carman Road", "Carmichael Road", "Carol Court", "Carroll Street", "Cary Street", "Castle Creek Road", "Catherine Street", "East", "Cedar Street", "Cemetery Access Road", "Centenary Street", "Center Street", "Chadwick Road", "Chamberlain Street", "Chambers Street", "Chapel Place", "Chapin Street", "Chapman Street", "Charles Place", "Charles Street", "Charlotte Street", "Charmel Drive", "Chase Avenue", "Chase Court", "Chelsea Square", "Chenago Bridge Road", "Chenago Street", "Chenango Bridge Road", "Chenango Bridge Street", "Chenango Lane", "Chenango River Road", "Chenango River Shore Road", "Chenango Road", "West", "Chenango Street", "Cherese Lane", "Cherry Lane", "Cheryl Drive", "Cheshire Road", "Chester Avenue", "Chestnut Street", "Chris Court", "Christopher Street", "Church Street", "Circle Drive", "Clapham Street", "Clarence Street", "Clarendon Drive", "Clark Avenue", "Clarke Street", "Clayton Avenue", "Clearview Avenue", "Clearview Place", "Cleveland Avenue", "Cliff Avenue", "Clifford Street", "Clifton Avenue", "Clifton Boulevard", "Cline Road", "Clinton Street", "Clubhouse Road", "Clyde Gruver", "Clyde Gruver Road", "Cobblestone Court", "Cohoes Street", "Colchester Drive", "Coleman Road", "Colesville Road", "Colfax Avenue", "College Drive", "South", "College Street", "College View Road", "Collier Street", "Columbia Avenue", "Columbine Drive", "Columbus Park E", "Columbus Street", "Commercial Alley", "Commercial Avenue", "Commercial Drive", "Congdon Place", "Conklin Avenue", "Conklin Forks Road", "Conklin Road", "Conti Court", "Corbett Avenue", "Corliss Street", "Cornell Avenue", "Cornish Avenue", "Corporate Drive", "Councilman Road", "Country Knoll Drive", "Country Trail", "County Road 105", "County Road 108", "County Road 109", "County Road 112", "County Road 113", "County Road 117", "County Road 121", "County Road 125", "County Road 132", "County Road 141", "County Road 145", "County Road 153", "County Road 157", "County Road 161", "County Road 165", "County Road 169", "County Road 173", "County Road 181", "County Road 185", "County Road 20", "County Road 217", "County Road 23", "County Road 4", "County Road 512", "County Road 52", "County Road 538", "County Road 540", "County Road 57", "County Road 64", "County Road 68", "County Road 69", "County Road 72", "County Road 73", "County Road 8", "County Road 89", "County Road 96", "County Road 97", "Court Street", "Coventry Lane", "Crandall Street", "Crary Avenue", "Crestmont Road", "Crocker Hill Road", "Cross Street", "Croydon Road", "Curran Avenue", "Cutler Pond Road", "Cynthia Drive", "Cypress Street", "Daisy Drive", "Dale Court", "Daniel Drive", "Dau Court", "David Avenue", "David Court", "Davis Road", "Davis Street", "Deborah Drive", "Decatur Street", "Decker Road", "Dedrick Hill Road", "Deer Run Lane", "Deerfield Drive", "Deerfield Place", "Deforest Street", "Delavan Avenue", "Dellwood Place", "Dellwood Road", "Delmar Street", "Dennison Avenue", "Denton Road", "Depot Hill Road", "Depot Street", "Devon Boulevard", "Dewey Avenue", "Diane Drive", "Dickinson Avenue", "Dickinson Manor", "Dickinson Street", "Dimmock Hill Road", "Division Street", "Dogwood Drive", "Dogwood Lane", "Donna Court", "Donna Lane", "Dorman Road", "Dorothy Street", "Doubleday Street", "Douglas Drive", "Downs Avenue", "Druid Place", "Duane Avenue", "Duell Road", "Duffy Court", "Duke Drive", "Duke Road", "Duke Street", "Dunham Hill Road", "Duryea Road", "Dutchess Road", "Dwight Street", "E Catherine Street", "E Clapham Street", "E Clinton Street", "E Dorman Road", "E Frederick Street", "E Hamton Road", "E Hill Road", "E Niles Road", "E Svc Road", "E Thomas Street", "Earle Drive", "East Avenue", "East Street", "Eaton Place", "Echo Lane", "Edelweiss Lane", "Edgebrook Road", "Edgecomb Road", "Edgewood Road", "Edison Avenue", "Edna Avenue", "Edwards Lane", "Edwards Road", "Edwards Street", "Edwin Lane", "Elaine Drive", "Eldredge Street", "Elisabeth Lane", "Elizabeth Lane", "Elizabeth Street", "Ellen Street", "Ellis Road", "Ellsworth Road", "Elm Drive", "Elm Street", "Elmwood Avenue", "Elwell Avenue", "Elwood Avenue", "Ely Park Boulevard", "Ely Street", "Ely", "Emma Street", "Emmett Street", "End Avenue", "English Street", "Erie Street", "Espial Drive", "Esther Avenue", "Ethel Street", "Euclid Avenue", "Evans Street", "Evelyn Place", "Everett Road", "Everett Street", "Everline Street", "Exchange Street", "Fairview Avenue", "Fairview Terrace", "Farm To Market Road", "Farrell Drive", "Farview Avenue", "Fayette Street", "Fazon Court", "Fellows Avenue", "Felters Road", "Fenton Avenue", "Ferndale Drive", "Fernwood Lane", "Field Street", "Flagg Road", "Flint Road", "Floral Avenue", "Florence Avenue", "Florence Street", "Flower", "Flower Street", "Flynn Avenue", "Foland Road", "Forest Hill Road", "Forest Hills Boulevard", "Forest Street", "Fowler Place", "Fox Hollow Road", "Fox Lane", "Fox Road", "Francis Street", "Frank Street", "Franklin Avenue", "Franklin Avenue Exd", "Franklin Street", "Frederick Road", "Frederick Street", "Fredick Road", "French Court", "Front Street", "Fuller Hollow Road", "Fuller Road", "Fuller Street", "Gage Road", "Gaines Street", "Gar Glen Drive", "Garden Avenue", "Gardner Road", "Garfield Avenue", "Gary Street", "Gates Street", "Gay Street", "Gaylord Street", "Gee Street", "Genesee Avenue", "Geneva Street", "George Street", "Gerard Avenue", "Gilbert Street", "Giles Street", "Gillen Drive", "Gillespie Road", "Gilmore Avenue", "Ginny Lane", "Girard Avenue", "Glen Avenue", "Glenwood Avenue", "Glenwood Road", "Goethe Street", "Gold Street", "Gorden Street", "Gordon Drive", "Gordon Place", "Grace Street", "Grand Avenue", "Grand Boulevard", "Grand Street", "Grandview Avenue", "Grandview Drive", "Grandview Street", "Grant Avenue", "Grant Road", "Grant Street", "Gratsinger Road", "Gray Court", "Gray Street", "Green Meadow Lane", "Green Street", "Gregory Avenue", "Gregory Lane", "Gregory Road", "Griffis Street", "Griswold Street", "Grummon Street", "Guilfoyle Avenue", "Hadsell Court", "Hadsell Road", "Haendel Street", "Hairpin Turn Road", "Halford Street", "Hall Street", "Hallam Street", "Hamilton Street", "Hamton Road", "Hance Road", "Hancock Street", "Hand Road", "Harding Avenue", "Harding Lane", "Harmony Lane", "Harrison Street", "Hartley Road", "Haskins Avenue", "Hastings Street", "Hawkins Road", "Hawley Street", "Hawleyton Road", "Hawleyton Tpke", "Hawthorne Road", "Hayden Street", "Hayes Road", "Hayes Street", "Hazard Hill Road", "Hazel Street", "Heath Drive", "Heights Court", "Helen Street", "Hemlock Lane", "Henry Street", "Herman Avenue", "Hiawatha Trail", "Hickory Lane", "Hickory Road", "Hidden Pine Court", "High Street", "Highland Avenue", "Highland Road", "Hill Road", "Hill Street", "Hillcrest Avenue", "Hillside Avenue", "Hillside Drive", "Hilltop Drive", "Hinds Street", "Hiner Road", "Hi-Over Road", "Hodge Avenue", "Hodge Road", "Hoffman Drive", "Hogan Road", "Holland Avenue", "Holland Street", "Holmes Place", "Home Avenue", "Homer Street", "Hospital Hill Road", "Hotchkiss Avenue", "Hotchkiss Street", "Houdlum Hill Road", "Howard Avenue", "Howard Drive", "Howell Road", "Hoyt Avenue", "Hudson Street", "Hughes Street", "Hunters Landing Road", "Indiana Street", "Industrial Park Drive", "Ingraham Hill Road", "Iris Drive", "Irving Avenue", "Isbell Street", "Iva Avenue", "Iva Street", "Ivan Lane", "Ivanhoe Road", "J T Boulevard", "Jackson Road", "Jackson Street", "Jacobs Highway", "James Street", "Jameson Road", "Janette Avenue", "Jarvis Street", "Jason Drive", "Jay Street", "Jean Court", "Jefferson Avenue", "Jefferson Street", "Jeffrey Drive", "Jerome Avenue", "Jessie Drive", "Jewell Avenue", "John Smith Road", "John Street", "Johnson Avenue", "Johnson Road", "Johnson Street", "Jolen Drive", "Jones Street", "Judson Avenue", "Julian Street", "June Street", "Jutland Road", "Kabanek Road", "Kane Avenue", "Karen Court", "Karlada Drive", "Kastka Street", "Kattelville Road", "Keeler Avenue", "Kendall Avenue", "Kenilworth Road", "Kennedy Road", "Kennedy Street", "Kimball Street", "King Avenue", "Kings Row", "Kinney Street", "Kirkwood Avenue", "Knapp Road", "Kneeland Avenue", "Kolb Road", "Kostyshak Road", "Kraff Road", "Krager Road", "Kress Street", "la France Road", "la Grange Street", "Lake Avenue", "Lakeview Terrace", "Lamont Street", "Lanesboro Street", "Larchmont Road", "Larchmount Road", "Lathrop Avenue", "Lathrop Road", "Laurel Avenue", "Laurie Brook Drive", "Lawson Court", "Lawton Avenue", "Leaside Avenue", "Leekville Road", "Lennox Drive", "Lenox Lane", "Leon Avenue", "Leonard Lane", "Leroy Street", "Lester Avenue", "Lewis Road", "Lewis Street", "Liberty Street", "Lillian Drive", "Lincoln Avenue", "Lincoln Street", "Linda Drive", "Linden Street", "Lindow Lane", "Link Drive", "Lisi Lane", "Lisle Avenue", "Livingston Street", "Locke Drive", "Lockwood Street", "Lois Avenue", "Lois Street", "Lolita Street", "Longview Avenue", "Lookout Street", "Loretta Drive", "Lori Lane", "Lorraine Avenue", "Lotus Avenue", "Loughlin Road", "Louisa Street", "Lourdes Road", "Lowell Drive", "Lower Stella Ireland Road", "Lt Vanwinkle Drive", "Lucy Street", "Lydia Street", "Lyon Street", "Macomber Avenue", "Macon Street", "Maiden Lane", "Main Street", "Manier Avenue", "Manor Drive", "Maple Avenue", "Maple Street", "Maplewood Drive", "Margaret Street", "Margery Street", "Maria Boulevard", "Maria Manor S", "Maria Mnr", "Marian Terrace", "Marilyn Avenue", "Marion Court", "Marion Street", "Marion Terrace", "Markay Court", "Market Street", "Martha Street", "Mary Drive", "Mary Street", "Masker Road", "Mason Avenue", "Mather Street", "Mathews Road", "Matias Road", "Matis Street", "Matthew Court", "Matthew Drive", "Matthews Road", "Matthews Street", "Maxian Road", "May Street", "Maye Street", "McD Boundary", "McDonald Avenue", "McNamara Avenue", "Mead Road", "Meadow Street", "Meadowood Lane", "Medford Street", "Melcher Street", "Mendelsohn Street", "Merrick Street", "Merrill Road", "Merrill Street", "Merritt Street", "Michael Road", "Middle Stella Ireland Road", "Midway Drive", "Midwood Drive", "Mildred Avenue", "Mildred Street", "Miles Street", "Milford Street", "Milks Road", "Mill Road", "Mill Street", "Millard Avenue", "Miller Street", "Minden Avenue", "Minerva Avenue", "Mitch Avenue", "Mitchell Avenue", "Moeller Street", "Moffatt Avenue", "Mohawk Street", "Monroe Street", "Montague Street", "Montgomery Street", "Montour Street", "Montrose Avenue", "Moody Street", "Moore Avenue", "Moore Street", "Moran Court", "Morgan Road", "Morgan Street", "Morningside Drive", "Morris Street", "Morrison Avenue", "Mountain Road", "Mountain Terrace", "Mountainview Drive", "Mozart Street", "Muckey Road", "Mulberry Street", "Munsell Street", "Murphy Avenue", "Murphy Road", "Murray Street", "Mygatt Street", "Myrtle Avenue", "N Broad Street", "N Broome Street", "N Depot Street", "N Ely", "N Ely Street", "N Floral Avenue", "N Griswold Street", "N Louisa Street", "N Moeller Street", "N Morningside Drive", "N Way Street", "N Windy Hill Road", "N Wisconsin Drive", "N Woodhill Avenue", "Nash Street", "New Ireland Road", "New Street", "Newman Avenue", "Newton Avenue", "Newton Street", "Niles Road", "Norfolk Road", "Norman Road", "Normandy Court", "North Avenue", "North Road", "North Street", "Norton Drive", "Norton Road", "Nowlan Road", "Noyes Road", "Oak Drive", "Oak Hill Road", "Oak Street", "Oak Tree Drive", "Oakridge Drive", "Oconnell Road", "Ogden Street", "Old Front Street", "Old Pennsylvania Avenue", "Old River Road", "Old State Road", "Oliver Street", "Olmstead Street", "Oneonta Street", "Orchard Avenue", "Orchard Road", "Orton Avenue", "Oswego Street", "Otseningo Street", "Otsiningo Park", "Ouaquaga Road", "Overbrook Avenue", "Overbrook Drive", "Overland Drive", "Packard Street", "Page Road", "Page Street", "Palmer Road", "Palmer Street", "Pamela Drive", "Panorama Drive", "Park Avenue", "Park Lane", "Park Road", "Park Street", "Park Terrace Place", "Parkway Place", "Parkway Street", "Parkwood Lane", "Parsons Street", "Partridge Lane", "Patch Road", "Patricia Street", "Patrick Avenue", "Paul Drive", "Paula Street", "Payne Way", "Pearl Avenue", "Pearne Street", "Pecka Road", "Peckham Road", "Peer Street", "Pembroke Drive", "Peninsula Drive", "Penn View Drive", "Pennsylvania Avenue", "Penny Lane", "Penny Street", "Penston Road", "Perkins Avenue", "Perry Road", "Perry Street", "Peterson Road", "Phelps Street", "Phillips Drive", "Phinn Avenue", "Pierce Creek Road", "Pierce Street", "Pine Drive", "Pine Street", "Pinewood Drive", "Pioneer Drive", "Platt Street", "Pleasant Avenue", "Pleasant Court", "Pleasant Street", "Poland Avenue", "Popes Ravine Road", "Poplar Hill Road", "Port Road", "Porter Avenue", "Powderhouse Road", "Powers Road", "Prague Street", "Pratt Court", "Prentice Boulevard", "Prentice Hill Road", "Prentice Road", "Prescott Road", "Proctor Street", "Progy Road", "Prospect Avenue", "Prospect Street", "Pulaski Street", "Quaker Lake Road", "Queen Street", "Quinn Road", "Ransom Road", "Renole Drive", "Republic Street", "Reservoir Street", "Rexford Street", "Rexleigh", "Reynolds Circle", "Rhodes Road", "Richard Avenue", "Richard Road", "Richmond Avenue", "Ridge Road", "Ridge Street", "Ritchie Road", "River Road", "River Street", "Riverside Cemetery Road", "Riverside Drive", "Riverside Street", "Riverview Avenue", "Riverview Lane", "Riverview Road", "Riverview Street", "Roberts Road", "Roberts Street", "Robinson Street", "Rochelle Road", "Rogers Mountain Way", "Rollins Street", "Ronan Street", "Roosevelt Avenue", "Rosedale Drive", "Ross Hill Road", "Rossmore Place", "Rotary Avenue", "Rowe Avenue", "Rozelle Road", "Rubin Avenue", "Rugby Place", "Rugby Road", "Rundall Place", "Rush Avenue", "Russell Road", "Ruth Court", "Ruth Street", "Rutherford Street", "Ruthven Place", "S College Drive", "S Depot Street", "S Fredick Road", "S Morningside Drive", "S Mountain Road", "S Mountain Terrace", "S Washington Street", "S Wisconsin Drive", "S Woodhill Avenue", "S Woodhill Road", "Saddlebrook Drive", "Saddlemire Road", "Saint Cyril Avenue", "Saint John Avenue", "Saluda Street", "Sandy Lane", "Sanitaria Springs Road", "Saratoga Avenue", "Sarbro Square", "Savitch Road", "Schiller Street", "Schubert Street", "Scudder Avenue", "Sears Road", "Security Mutual", "Seminary Avenue", "Seneca Street", "Serrell Avenue", "Seymour Avenue", "Seymour Street", "Shaw Place", "Sheldon Street", "Sherman Drive", "Sherwood Avenue", "Shipman Road", "Shore Acres Drive", "Silba Place", "Silver Street", "Sky View Lane", "Skyview Lane", "Slauson Avenue", "Smith Avenue", "Smith Hill Road", "Smith Road", "Snow Avenue", "South Street", "Sowden Street", "Spaulding Road", "Spellicy Boulevard", "Spring Forest Avenue", "Spring Lane", "Spring Street", "Springer Road", "Spruce Street", "Spud Lane", "Spurr Avenue", "St Clair Avenue", "St Clair Road", "Stacy Drive", "Standish Avenue", "Stanford Place", "Stanford Road", "Stanley Street", "Starr Avenue", "State Line Road", "State Road", "State Route 12", "State Route 17C", "State Route 369", "State Route 434", "State Route 7", "State Route 7a", "State Route 7b", "State Street", "Stearns Road", "Stella New Ireland Road", "Stephanie Lane", "Stephen Drive", "Stevens Road", "Stever Drive", "Stokes Avenue", "Stone Road", "Stone Street", "Stonecrest Court", "Stonecrest Drive", "Stratford Place", "Stratmill Road", "Stuart Street", "Sturges Street", "Stuyvesant Street", "Summer Street", "Summit Avenue", "Sumner Avenue", "Sundew Way", "Sunrise Drive", "Sunset Avenue", "Sunset Drive", "Sunset Way", "Susan Street", "Susquehanna Street", "Svc Road", "Swift Road", "Taft Avenue", "Taylor Place", "Teeburn Boulevard", "Telegraph Street", "Terrace Avenue", "Terrace Drive", "Terry Avenue", "The Arena Street", "The Circuit Street", "Theresa Boulevard", "Thistle Way", "Thistlewood Drive", "Thomas Road", "Thomas Street", "Thompson Street", "Thorp Street", "Thorpe Street", "Timber Bluff Court", "Timberland Drive", "Titchener Place", "Tokos Road", "Tompkins Street", "Tony Street", "Towpath Road", "Track Drive", "Tracy Street", "Trafford Road", "Travis Avenue", "Travis Drive", "Treadwell Road", "Tremont Avenue", "True Avenue", "Truesdell Street", "Tudor Street", "Twining Street", "Unadilla Street", "Upper Front Street", "Upper Stella Ireland Road", "Upper Taft Avenue", "US Highway 11", "Utica Avenue", "Utica Road", "Valley Street", "Valley View Avenue", "Valley View Court", "Valley View Drive", "Van Etten Road", "Van Ness Road", "Vankuren Drive", "Varick Street", "Vermont Avenue", "Verneth Drive", "Vestal Avenue", "Vestal Pkwy E", "Via Yezzi", "Victoria Drive", "Victory Avenue", "Vincent Court", "Vincent Street", "Vine Street", "Virgil Street", "Virginia Avenue", "W Chenango Road", "W End Avenue", "W Hamton Road", "W Lincoln Street", "W State Street", "W Svc Road", "Wagner Street", "Waldorf Street", "Wales Avenue", "Wall Street", "Wallace Road", "Walnut Street", "Walter Avenue", "Walter Street", "Warner Road", "Washington Street", "Water Street", "Watson Avenue", "Way Street", "Wayman Road", "Wayne Avenue", "Webb Road", "Webster Court", "Webster Street", "Weslar Court", "West Street", "West Svc Road", "Westerly Way", "Westland Court", "Westmoor Place", "Westview Terrace", "Westwood Court", "Whitcomb Drive", "White Street", "Whiting Street", "Whitney Avenue", "Wightman Drive", "Wilcox Road", "Wilcox Street", "Willard Street", "William Road", "William Street", "Williams Place", "Willis Road", "Willow Lane", "Wilson Hill Road", "Wilson Street", "Winding Way", "Windy Hill Road", "Winston Drive", "Wisconsin Drive", "Wittman Lane", "Wolfinger Way", "Woodhill Avenue", "Woodhill Court", "Woodhill Road", "Woodland Avenue", "Woodland Drive", "Woodland Road", "Woodlawn Drive", "Woodruff Avenue", "Woodside Avenue", "Woodworth Road", "Wynne Road", "Yager Street", "Zane Road", "44 Hawley Street", "236 Washington Street", "211 Henry Street", "129 Main Street", "191 Court Street", "30 Front Street", "60 Morgan Road", "58-78 Beethoven Street", "North Shore Drive", "1 Otsiningo Park", "165 Clinton Street", "246 Clinton Street", "81 Clinton Street", "195 State Street", "222 Water Street", "219 Washington Street", "211 Washington Street", "31 Lewis Street", "96 Front Street", "71 Court Street", "135 Washington Street", "60 Court Street", "45 Lewis Street", "111 Chenango Street", "117 Robinson Street", "1200 Vestal Avenue", "1108 Upper Front Street", "126 Clinton Street", "20 Hawley Street", "2-8 Hawley Street", "225 Water Street", "400 Prospect Street", "74 Carroll Street", "48 Willow Street", "315 Clinton Street", "42 Chenango Street", "125 Park Avenue", "217 Washington Street", "184 Main Street", "186 State Street", "258 Washington Street", "205 State Street", "192 State Street", "840 Upper Front Street", "4400 Vestal Parkway East", "1915 Vestal Parkway West", "698 Underwood Road", "300 Lincoln Avenue", "1500 Airport Road", "614 River Road", "1 Otsiningo Street", "Columbus Park", "Government Plaza", "2505 Vestal Parkway East", "3208 Vestal Parkway East", "3701 Vestal Parkway East", "2317 Vestal Parkway East", "1308 Vestal Parkway East", "2437 Vestal Parkway East", "2429 Vestal Parkway East", "2507 Vestal Parkway East", "2553 Vestal Parkway East", "2545 Vestal Parkway East", "2445 Vestal Parkway East", "2409 Vestal Parkway East", "2405 Vestal Parkway East", "912 Vestal Parkway East", "1112 Vestal Parkway East", "1200 Vestal Parkway East", "3737 Vestal Parkway East", "3748 Vestal Parkway East", "4105 Vestal Parkway East", "4700 Vestal Parkway East", "4005 Vestal Parkway East", "3000 Vestal Parkway East", "3916 Vestal Parkway East", "3908 Vestal Parkway East", "3801 Vestal Parkway East", "3700 Vestal Parkway East", "3615 Vestal Parkway East", "3605 Vestal Parkway East", "3603 Vestal Parkway East", "3401 Vestal Parkway", "108 North Jensen Road", "108 Jensen Road", "1101 Bunn Hill Road", "4089 Vestal Road", "2807 Vestal Road", "225 Sycamore Street", "605 Vestal Parkway West", "516 Front Street", "111 Clayton Avenue", "Andrews Road", "Stratford Drive", "Myrtle Street", "Coleman Street", "Vestal Parkway East", "Vestal Parkway West", "Rano Boulevard", "Sycamore Street", "Bunn Hill Road", "Country Club Road", "Powder House Road", "South Road", "East Drive", "University Drive", "2220 Old Vestal Road", "3401 Vestal Road", "3708 Vestal Parkway East", "4610 Vestal Parkway East", "328 Vestal Parkway East", "2 North Nanticoke Avenue", "501 Maple Street", "525 Maple Street", "201 Oak Hill Avenue", "400 Glendale Drive", "Wheeler Place", "722 West Main Street", "117 Old State Road", "100 Oak Hill Avenue", "200 Oak Hill Avenue", "202 North Nanticoke Avenue", "332 Oak Hill Avenue", "118 Oak Hill Avenue", "21 Oak Hill Avenue", "116 Oak Hill Avenue", "128 Oak Hill Avenue", "2308 Watson Boulevard", "100 Hill Avenue", "300 Hill Avenue", "1401 Pine Street", "126 Odell Avenue", "108 Odell Avenue", "203 Odell Avenue", "300 Odell Avenue", "201 Hill Avenue", "109 Odell Avenue", "13 Washington Avenue", "27 Washington Avenue", "29 Washington Avenue", "108 Washington Avenue", "115 Washington Avenue", "215 Washington Avenue", "3140 Watson Boulevard", "3215 East Main Street", "1001 Union Center Highway", "1001 North Street", "935 Taft Avenue", "1701 North Street", "635 Dickson Street", "120 Vestal Avenue", "208 North Street", "107 North Street", "700 North Street", "412 Day Hollow Road", "800 Hooper Road", "534 Hooper Road", "409 Hooper Road", "3675 Sally Piper Road", "326 Jennings Street", "203 West Main Street", "11 Washington Avenue", "4 South Liberty Avenue", "101 Oak Hill Avenue", "1224 Campville Road", "1320 Campville Road", "3660 George F Highway", "2408 Watson Boulevard", "3523 Country Club Road", "1400 East Main Street", "3200 East Main Street", "2901 Watson Boulevard", "201 North Street", "98 CFJ Boulevard", "801 Hooper Road", "2 South Nanticoke Avenue", "116 Washington Street", "116 Washington Avenue", "601-635 Harry L Drive", "650 Harry L Drive", "629 Harry L Drive", "560 Harry L Drive", "119 Harry L Drive", "122 Baldwin Street", "227 Oakdale Road", "73 CFJ Boulevard", "4101 Watson Boulevard", "215 Main Street", "280 Main Street", "29 Willow Street", "36 Jennison Avenue", "47 Riverside Drive", "400 Riverside Drive", "73 Floral Avenue", "238 Main Street", "400 Main Street", "623 Main Street", "200 Grand Avenue", "1100 North Street", "2 Gannett Drive", "670 Harry L Drive", "4402 Watson Boulevard", "Oakdale Road", "CFJ Boulevard", "Watson Boulevard", "Harry L Drive", "Willow Street", "Jennison Avenue", "Hooper Road", "222 Water St Ste 101", "31 Lewis St", "205 State St", "119 Conklin Ave", "192 State St", "71 Robinson St", "1274 Upper Front St", "864 Upper Front St", "1000 Upper Front St", "225 Water St", "185 Court St", "1062 Chenango St", "169 Riverside Dr", "26 Court St", "38 Hawley St", "184 Main St", "1322 Front St", "904 Upper Front St", "31 Main St", "3849 Saddlemire Rd", "435 Glenwood Rd", "115 Henry St", "1213 Vestal Ave", "60 Hawley St", "1 Kattelville Rd", "44 Hawley St #1704", "38 Hawley St #14", "38 Hawley St #5", "38 Hawley St #4", "38 Hawley St #17", "38 Hawley St #3", "235 Court St", "259 Conklin Ave #1", "865 Hawleyton Rd", "18 Eldredge St", "17 Broad St", "279 Park Ave", "7 Harrison St", "92 Park Ave", "131 Front St", "1 Truesdell St", "183 Water St", "38 Carroll St", "North Shore Dr", "54 Fairview Ave", "191 Court St", "21 N Depot St Unit 1E", "30 Front St", "60 Morgan Rd", "167 Conklin Ave", "127-131 Washington St", "2-8 Hawley St", "315 Clinton St", "157 Susquehanna St", "53 Front St", "120 Hawley St", "71 State St", "63 Jarvis St", "450 Plaza Dr", "160 Riverside Dr", "101 South Jensen Rd", "528 Old Front St Ste 2", "20 Hawley St", "2 Court St #405", "22 Lydia St", "1 Grace St", "33 W State St #17", "10 Acre Pl", "39 Riverside Dr", "2304 Pierce Creek Rd", "120 E Hamton Rd", "40 Kendall Ave", "59 Main St", "215 Robinson St", "532 Front St", "Beethoven St & Seminary Ave", "Court St", "17 Broad Ave", "1 Clinton St", "4 Loretta Dr", "2405 Vestal Pkwy E", "2505 Vestal Pkwy E", "2521 Vestal Pkwy W", "4399 Vestal Pkwy E", "1200 Vestal Pkwy E", "4700 Vestal Pkwy E", "3208 Vestal Pkwy E", "248 Vestal Pkwy E", "2425 Vestal Pkwy E", "3140 Vestal Pkwy E", "3136 Vestal Pkwy E", "4501 Vestal Pkwy E", "3916 Vestal Pkwy E", "2443 Vestal Pkwy E", "2553 Vestal Pkwy E", "3013 Vestal Rd", "3701 Vestal Pkwy E", "4477 Vestal Pkwy E", "119 Rano Blvd", "3209 Vestal Pkwy E", "3120 Vestal Pkwy E", "1308 Vestal Pkwy E", "225 Sycamore St", "2429 Vestal Pkwy E #A", "2437 Vestal Pkwy E", "2317 Vestal Pkwy E #18", "2317 Vestal Pkwy E #F", "2317 Vestal Pkwy E #G", "3000 Vestal Pkwy E", "4005 Vestal Pkwy E", "1136 Front St", "152 Vestal Pkwy E", "3150 Vestal Pkwy E", "4700 Vestal Pkwy E #19", "3104 Vestal Pkwy E", "2807 Vestal Rd", "1112 Vestal Pkwy E", "412 Day Hollow Rd", "2409 NYS Route 26", "539 Hance Rd", "420 Murray Hill Rd", "2071 Vestal Pkwy W", "2101 Owego Rd", "2128 Owego Rd", "108 Jensen Rd", "4089 Vestal Rd", "2021 Vestal Pkwy", "4399 Vestal Pkwy", "3708 Vestal Pkwy E", "3605 Vestal Pkwy E", "120 Plaza Dr Ste B", "812 N Circle Dr", "1101 Bunn Hill Rd", "829 Main St", "4535 Vestal Rd", "245 Vestal Pkwy E", "175 Front St", "1801 Vestal Pkwy E", "4104 Vestal Rd", "1624 Castle Gardens Rd", "4100 Vestal Rd", "3900 Vestal Pkwy E", "253 Vestal Pkwy E", "1808 Vestal Pkwy E", "1036 Vestal Pkwy E", "3951 Vestal Pkwy E", "3151 Vestal Pkwy E", "2305 Vestal Rd", "3736 Vestal Pkwy E", "3032 Vestal Rd", "1908 Vestal Pkwy E", "120 Plaza Dr", "3140 Vestal Rd", "4417 Vestal Pkwy E", "200 Plaza Dr #A", "2508 Vestal Pkwy E", "2539 Vestal Pkwy E", "100 Rano Blvd", "333 Vestal Pkwy E", "3125 Vestal Rd", "24 Noyes Rd", "200 Plaza Dr", "416 Prentice Rd", "732 Vestal Pkwy E", "541 Vestal Pkwy W", "213 Stage Rd", "3100 Vestal Pkwy E", "200 N Main St", "140 Vestal Pkwy E", "237 Vestal Pkwy W", "313 Vestal Pkwy E", "4600 Vestal Pkwy E", "2813 Old Vestal Rd", "200 Stage Rd", "1206 Tracy Creek Rd", "320 N Jensen Rd #6", "612 Vestal Pkwy W", "3951 Vestal Pkwy E #3", "233 N Jensen Rd", "116 Vestal Rd", "138 Vestal Pkwy W", "3112 Vestal Pkwy E", "4024 Vestal Pkwy E", "111 Oak Hill Ave", "46 Washington Ave", "935 Taft Ave", "532 Hooper Rd", "1008 Union Center Maine Hwy", "1103 North St", "409 Day Hollow Rd", "310 Exchange Ave", "1400 E Main St", "800 Hooper Rd #320", "800 Hooper Rd", "1230 Foxboro Ln", "225 Harrison Ave", "1701 North St", "326 Jennings St", "635 Dickson St", "1320 Campville Rd", "1207 E Main St #2", "301 Badger Ave", "107 North St", "700 1/2 North St", "120 Vestal Ave", "1312 Monroe St", "208 North St", "633 Valleyview Dr", "12 Tudor Dr", "1461 Union Center Maine Hwy", "323 Chaumont Dr", "8 N Cleveland Pl", "3200 Watson Blvd", "100 N Duane Ave", "2801 E Main St", "600 Boswell Hill Rd", "49 Washington Ave", "711 Farm To Market Rd", "207 Hayes Ave", "29 Grant Ave", "1604 Union Center Maine Hwy", "605 W Main St #4596", "1012 King Hill Rd", "201 S Duane Ave", "311 Garfield Ave", "207 Carl St", "860 Hooper Rd", "404 W Main St", "32 Garfield Ave", "1207 E Main St", "1690 Union Center Maine Hwy", "228 Belknap Rd", "2408 Watson Blvd", "700 North St", "117 E Main St", "200 Oak Hill Ave", "13 Washington Ave", "215 Washington Ave", "1401 Pine St", "101 Oak Hill Ave", "126 Odell Ave", "300 Hill Ave", "100 Hill Ave", "118 Oak Hill Ave", "21 Oak Hill Ave", "116 Oak Hill Ave", "202 N Nanticoke Ave", "108 Odell Ave", "201 Hill Ave", "128 Oak Hill Ave", "201 North St", "203 Odell Ave", "2308 Watson Blvd", "332 Oak Hill Ave", "300 Odell Ave", "109 Odell Ave", "605 W Main St", "119 Harry L Dr", "601-635 Harry L Dr", "560 Harry L Dr", "511 Reynolds Rd", "255 Floral Ave", "724 Riverside Dr", "750 Harry L Dr", "101 Lester Ave", "71 Pratt Ave", "435 Main St", "307 Main St #231", "530 Columbia Dr", "246 Main St", "389 Harry L Dr", "625 Main St", "1364 Reynolds Rd", "89 Harry L Dr", "365 Harry L Dr", "401 Main St", "130 Main St", "765 Harry L Dr", "250 Main St", "249 Pollard Hill Rd", "7 Burns St", "15 Riverside Dr", "167 Oakdale Rd", "240 Riverside Dr", "16 Willow St", "800 Valley Plaza", "569 Harry L Dr", "265 Main St", "248 Main St", "400 Riverside Dr", "238 Main St", "307 Main St", "585 Main St", "165 Riverside Dr", "205 Dry", "84 Lumber", "64 Spud Ln", "A1 Halal Meat Groceries", "Aaron's", "201 Main St #2", "Air Temp Heating & Air", "1165 Upper Front St", "Airport Inn", "2166 Airport Rd #1", "Allies Blvd Book Store", "483 Court St", "Apple Dumpling Cafe", "131 Brooks Rd", "Apple Hills Fruit Farm", "Applebee's Grill + Bar", "842 Upper Front St", "Auchinachie Plumbing Heating & AC", "42 Frederick St", "Avcress Electronics", "32 Chenango Bridge Rd", "Belmar Pub", "95 Main St", "Binghamton Plaza", "33 W State St", "Blueox Energy Products & Services", "31 Brown St", "Brass Rail Grill", "180 Clinton St #1", "C&D Liquors", "1290 Upper Front St #6", "CVS Pharmacy", "1276 Upper Front St", "163 Robinson St", "11 Court St", "Erie Materials", "33 Phelps St", "Maines Food & Party Warehouse", "1018 Upper Front St", "Binghamton Black Bears", "1 Stuart St", "Binghamton Hots", "128 Washington St", "Binghamton Juice Company", "23 E Clinton St", "Ophthalmic Associates—Lourdes", "161 Riverside Dr", "Orion Beauty & Balance", "118 Washington St", "Prima Classa Salon", "1 Park Ave", "Perna Dental", "55 Oak St", "Wilson Dental", "289 Chenango St", "Progressive Dental", "51 Front St", "Gance's Complete Catering", "602 Old Front St", "Marilu's Catering", "30 Emma St", "Two Rivers Chiropractic", "1121 Front St", "Chenango Chiropractic", "Overhead Door Company of Binghamton", "302 Front St", "Ely Park Golf Course", "67 Ridge St", "Pro-Tech Security", "1250 Front St", "Minute Key", "1318 Upper Front St", "Bennedum's", "350 State St", "Mike Reid—Paragon Home Loans", "32 W State St #102", "The Goldsmith", "Remlik's Grille & Oyster Bar", "Station 45 American Chop House", "45 Lewis St", "The Grove", "65 Court St Suite B", "The Relief Pitcher", "197 Conklin Ave", "Sweet Treats Cafe", "46 S Washington St", "South City Pub & Grill", "1200 Vestal Ave", "TravelCenters of America", "753 Upper Court St", "KLAW Industries", "Johnson Outdoors", "625 Conklin Rd", "Parlor City Paper Box Co.", "2 Eldredge St", "Doron Precision Systems", "150 Corporate Dr", "21st Century Pools Spas & Patio Furniture", "Acoustic Images", "Action Graphic Services", "Acupuncture Center", "Affordable Dentures", "All About Scuba", "An Elegant Limousine Co.", "Animal Care Hospital", "Applebee's Neighborhood Grill & Bar", "Avnet", "Barbells of Binghamton", "Bare Necessities Electrolysis Studio", "Battery World", "Best Buy", "Bill's Garden Center", "Blanding Electric", "429 Commerce Rd", "Blue Ocean Divers", "1500 Vestal Pkwy E", "Butler Law Offices", "231-241 Main St", "California Grill", "912 Vestal Pkwy E", "Clay Ground", "736 Vestal Pkwy E", "Detrick Family Chiropractic", "601 Gates Rd", "Dr. Jin Fang Acupuncture", "1901 Vestal Pkwy E", "Dreamakers Kustoms", "305 Vestal Pkwy E", "Drum School", "4517 Vestal Rd", "Eagle Entertainment", "320 N Jensen Rd #3", "Eastern Copy Products", "423 Commerce Rd", "Educational Karate Program", "317 Vestal Pkwy W", "EFMark", "3200 Vestal Rd", "Olum's Furniture & Appliances", "Liquor Town", "Miller Hyundai", "Matthews Kia", "Lalor Family Dental", "Taylor Rental Center", "136 N Jensen Rd", "Above and Beyond Custom Events", "117 Rano Blvd #1012", "Vestal Center Club", "2409 NY-26", "Jablon Studios", "2240 Coleman St", "Nyala Alpaca Farm", "104 Rockwell Rd", "Valenta Farm", "528 Ross Hill Rd", "Spice 'O Life Farm", "97 Underwood Rd", "Floor Coverings International", "1500 Vestal Pkwy E #103A", "Edible Arrangements", "Comfort Gifts & Engraving", "Coleman & Daniels Funeral Home", "765 Main St", "Chucksters", "1915 Vestal Pkwy W", "Favorite Color", "320 N Jensen Rd", "Card One Concepts", "341 Marion St", "Id8 Creative", "Susan Jablon Studio", "408 Front St", "Kraft Cabinet Co.", "1005 Main St", "Vestal Wine & Liquor Store", "146 Vestal Pkwy W", "Parkway Wine & Spirits", "3912 Vestal Pkwy E", "KeyMe Locksmiths", "PetSmart", "3132 Vestal Pkwy E", "Quick-tag", "Vestal Playful Pets", "3036 Vestal Rd", "Tractor Supply Co.", "154 Vestal Pkwy W", "Baker's Plumbing & Heating", "1140 Front St", "Petcosky Companies", "421 Commerce Rd", "Tri Bro Supply", "232 Vestal Pkwy W", "Zabadal Plumbing Heating & Air Conditioning", "220 Front St", "VIP Storage", "3201 Stewart Rd", "Dimon & Bacorn", "444 Commerce Rd", "American Mini Storage", "Choconut Self Storage", "204 Front St", "Close Quarters Sports Bar", "Concordia Restaurant", "Daughters of Columbus / Sons of Italy Lodge", "De Gennaro's Catering", "Di Cotta's Italian Restaurant", "Geiger & Archer Booksellers", "Impressions Hair Salon", "Jaret's Stuffed Cupcakes", "Jax Signs", "Jim Roma's Bakery", "Joey's Pizza & Italian Ice", "New Life Ministries", "OGGI Concrete Forms & Accessories", "Rico's Barber Shop / NY Styles", "Ristorante Dell'Arco", "Rossi's Pizza", "St. Anthony of Padua Church", "Thrive—A Northside Salon", "Delta Precast", "BDM Architectural Products", "Eye Contact by Kathy", "New Horizon Eyewear", "Pecora Ophthalmology", "Murray's Tile & Marble", "Quality Steam Cleaning", "LaRosa Carpet", "19 Delaware Ave", "Endwell Rug Co.", "3646 George F Hwy", "Gates Garage Door Company", "1339 Campville Rd", "TechMD", "111 Grant Ave Ste 103", "Raysor Computer Repair", "101 Washington Ave", "Rich Interiors", "516 E Main St", "Ruby Jewelry Co.", "201 E Main St", "The Jewelry Shop", "2008 North St", "Conti Jewelers", "Re-Bath", "105 S Duane Ave", "Rome Bath Remodeling", "407 Airport Rd", "Empire Shower", "1316 Campville Rd Ste 2", "Northside Wine & Liquor", "1005 North St Ste 7", "Glendale Spirits", "1226 Campville Rd", "Mister Koffee Service", "1460 Union Center Maine Hwy", "Storage Sense", "301 Glendale Dr", "The Storage Mall—Endicott", "1400 Campville Rd", "Laing Self Storage—Endwell", "105 Brink St", "Laing Self Storage—Endicott", "709 North St", "Peoplelink Staffing Solutions", "1701 North St Bldg 46-2", "Axiom Consulting", "126 W Main St #1", "Alimontis Family Restaurant", "800 Hooper Rd Ste 4", "Camco Manufacturing", "2 N Nanticoke Ave", "Precision Construction Co.", "2000 North St", "Charlys Wooden Toys", "3120 Andover Rd", "Simplex Grinnell", "1207 Campville Rd", "Frank's Salon", "23 Washington Ave #1", "Sanzo Specialties", "123 W Main St", "Dugout Sportsbar", "Endicott", "8 S Nanticoke Ave", "Aladdin Mediterranean Restaurant", "1 Washington Ave", "Alexander's Cafe & Sweet Endings", "1707 E Main St", "All Things Sicilian", "408 Airport Rd", "Ames Automotive", "115 Nanticoke Ave", "Angel's Closet", "4 Washington Ave", "Angeline's Flower & Gift Shop", "1306 Monroe St", "Antonio's Bar & Trattoria", "100 Oak Hill Ave", "Apex Automotive Installations", "311 N Page Ave", "Apollo Partners", "111 Grant Ave Ste 109", "Arac Enterprises", "407 W Main St", "Arash", "1550 Union Center Hwy", "Aratura", "1635 Union Center Maine Hwy", "Arctic Water", "13 S Kelly Ave", "Aria on the Avenue", "56 Washington Ave", "Armor Restoration", "1226 NY-17C", "Augustine Construction", "CNY Tree Service", "282 Kay Rd", "Sam A. Lupo & Sons", "625 Dickson St", "Stu's Place", "114 N Page Ave", "The Kitchen Counter", "501 W Main St", "Frank's Collision & Paint", "Gerber Collision & Glass", "Autopart International", "The Rob Salamida Co.", "Darkest Desire Studios", "Upwordz Consulting", "Innovation Associates", "Greenery Spot", "Future Faces Child Care & Learning Center", "Peace of Mind Social Adult Day Program", "Broome County KinderCare", "Carle School of Irish Dance", "The Purpose Company", "DudsnSudsLaundry.HL", "164 Harry L Dr", "Cooper Electric", "4210 Watson Blvd", "L&M Electric", "24 Brown St", "Friedman Electric", "Schaedler Yesco Distribution", "117 Oakdale Rd", "Tom Ellis Refrigeration, AC & Heating", "9 Commercial Dr", "Major Engineering", "174 Fredericks Rd", "TSC Construction", "129 Brown St", "NYPenn Trade Center", "The Chalk Market", "Lisa Feigenbaum Designs", "425 Main St", "Banter by Piercing Pagoda", "Van Cott Jewelers", "Zales", "601 Harry L Dr", "Competition Kitchens", "Penn Granite", "733 Innovation Way", "Slavin's Old Time Workbench", "228 Corliss Ave", "John's Tree Service & Landscaping", "775 Harry L Dr", "Turf Grow", "63 Arbutus Rd", "Northern Scapes", "1565 E Maine Rd", "A Great Choice Lawn Care & Landscaping", "100 Oakdale Rd", "Hogan, Sarzynski, Lynch, DeWind & Gregory", "520 Columbia Dr", "Michael G. Surowka", "520 Columbia Dr #204", "Johnson City Liquor & Wine", "670 Harry L Dr", "Oakdale Wine & Liquor", "576 Harry L Dr", "Willow Street Wine & Liquor", "14 Willow St", "2 Gannett Dr", "Spectra Products", "APEX Combat Sports", "19 Avenue D Ste 3", "Binghamton Martial Arts", "Martial Arts Kickboxing Circuits", "1 Chrisfield Ave", "Sole City Coffee Co."];

function AutocompleteInput({ id, placeholder, value, onChange }) {
  const [isOpen, setIsOpen] = useState(false);
  const [activeIndex, setActiveIndex] = useState(-1);
  const wrapperRef = useRef(null);
  const suggestions = value
    ? locations.filter((location) => location.toLowerCase().startsWith(value.toLowerCase()))
    : [];
  useEffect(() => {
    function handleOutsideClick(event) {
      if (wrapperRef.current && !wrapperRef.current.contains(event.target)) {
        setIsOpen(false);
        setActiveIndex(-1);
      }
    }
    document.addEventListener('mousedown', handleOutsideClick);
    return () => document.removeEventListener('mousedown', handleOutsideClick);
  }, []);
  function chooseSuggestion(location) {
    onChange(location);
    setIsOpen(false);
    setActiveIndex(-1);
  }
  function handleKeyDown(event) {
    if (event.key === 'Escape') {
      setIsOpen(false);
      setActiveIndex(-1);
      return;
    }
    if (!isOpen || suggestions.length === 0) return;
    if (event.key === 'ArrowDown') {
      event.preventDefault();
      setActiveIndex((current) =>
        current >= suggestions.length - 1 ? 0 : current + 1
      );
    } else if (event.key === 'ArrowUp') {
      event.preventDefault();
      setActiveIndex((current) =>
        current <= 0 ? suggestions.length - 1 : current - 1
      );
    } else if (event.key === 'Enter' && activeIndex >= 0) {
      event.preventDefault();
      chooseSuggestion(suggestions[activeIndex]);
    }
  }
  function handleChange(event) {
    onChange(event.target.value);
    setActiveIndex(-1);
    setIsOpen(Boolean(event.target.value));
  }
  return (
    <div className="autocomplete-field" ref={wrapperRef}>
      <input
        type="search"
        id={id}
        name={id}
        value={value}
        onChange={handleChange}
        onKeyDown={handleKeyDown}
        onFocus={() => setIsOpen(Boolean(value))}
        placeholder={placeholder}
        aria-label={placeholder}
        aria-autocomplete="list"
        aria-expanded={isOpen && suggestions.length > 0}
        aria-controls={`${id}-suggestions`}
        autoComplete="off"
      />
      {isOpen && suggestions.length > 0 && (
        <div
          id={`${id}-suggestions`}
          className="autocomplete-items"
          role="listbox"
        >
          {suggestions.map((location, index) => (
            <div
              key={location}
              role="option"
              aria-selected={index === activeIndex}
              className={
                index === activeIndex
                  ? 'autocomplete-option autocomplete-active'
                  : 'autocomplete-option'
              }
              onMouseDown={(event) => event.preventDefault()}
              onClick={() => chooseSuggestion(location)}
            >
              <strong>{location.slice(0, value.length)}</strong>
              {location.slice(value.length)}
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

function App() {
  const [start, setStart] = useState('');
  const [end, setEnd] = useState('');
  const [sLng, setSLng] = useState(-75.9677);
  const [sLat, setSLat] = useState(42.0893);
  const [eLng, setELng] = useState(-75.9677);
  const [eLat, setELat] = useState(42.0893);
  const [route, setRoute] = useState([]);
  //----------
  const sendData = async (url = "", data = {}) => {
      const response= await fetch(url, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(data)
      });
      return response.json();
    };
  //----------
  
  useEffect(()=>{
    let cancel = false;
    const timer = setTimeout(async ()=>{
      sendData('http://127.0.0.1:8000/make-address-into-coordinates',
        {
          user_location_name: start,
          destination_name: end
        })
        .then(data => {
          console.log(data)
          setSLat(data.ulatitude)
          setSLng(data.ulongitude)
          setELat(data.dlatitude)
          setELng(data.dlongitude)
        })
        .catch(error => {
          if (!cancel){console.error('Error:', error);}
        });
    }, 500);
    return ()=>{
      clearTimeout(timer)
      cancel = true;
    };
  }, [start,end]);
  
  function findRoute() {
    if (start && end) {
      alert(`Finding route from ${start} to ${end}`);
      // Use sLat, sLng, eLat, and eLng when connecting the route service.
      sendData('http://127.0.0.1:8000/plan-trip',{
        user_location_name: start,
        destination_name: end
      })
      .then(data =>{
        console.log(data)
        setSLat(data.user_location.lat)
        setSLng(data.user_location.long)
        setELat(data.final_destination.lat)
        setELng(data.final_destination.long)
        //let tmp = data.pickup_stop
        //while (tmp != data.dropoff_stop){
        //  
        //}
      })
      .catch(error => {
        console.error('Error:', error);
      });
      
    } else {
      alert('Please select a start and end location.');
    }
  }

return (
  <main>
  <section id="spacer"></section>
  <header>
  <h1>🚌 BU Bus System</h1>
  <p>Find the best way to get around Binghamton University!</p>
  </header>
  <section className="route-search">
    <div className="autocomplete">
      <AutocompleteInput
        id="startInput"
        placeholder="Where are you starting?"
        value={start}
        onChange={(value) => setStart(value)}
      />
    <p>to</p>
    <AutocompleteInput
      id="endInput"
        placeholder="Where do you want to go?"
        value={end}
        onChange={(value) => setEnd(value)}
      />
    </div>
    <button type="button" onClick={findRoute}>
      Find Route
      </button>
    </section>

    <section className="map-container">
      <BingMap
        sLng={sLng}
        sLat={sLat}
        eLng={eLng}
        eLat={eLat}
        route={route}
      />
    </section>
  </main>
);}

export default App;
