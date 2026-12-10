
classdef Planet
   properties
      mass_relation {mustBeNumeric}
   end
   methods
       function obj = Planet(val)
        if val == "Mercury"
            obj.mass_relation = 6023600;
        end
        if val == "Venus"
            obj.mass_relation = 408523.719;
        end

        if val == "Earth"
            obj.mass_relation = 328900.561400;
        end

        if val == "Mars"
            obj.mass_relation = 3098703.59;
        end

        if val == "Jupyter"
            obj.mass_relation = 1047.348644;
        end

        if val == "Saturn"
            obj.mass_relation = 3497.9018;
        end
        
        if val == "Uranus"
            obj.mass_relation = 22902.98;
        end

        if val == "Neptune"
            obj.mass_relation = 19412.26;
        end

    end
   end
end



