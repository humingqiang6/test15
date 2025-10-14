<template>
  <div>
    <h1>Vue Custom Directive Example</h1>
    <input v-focus type="text" placeholder="This input will be focused on render" />
    <br><br>
    <input type="text" placeholder="This input will NOT be focused" />
  </div>
</template>

<script>
export default {
  name: 'FocusInputDirective',
  directives: {
    // Define the custom 'focus' directive inline
    focus: {
      // The directive's lifecycle hook
      mounted(el) {
        // Focus the element when the directive is mounted
        el.focus();
      }
    }
  }
}
</script>

<style scoped>
div {
  padding: 20px;
}
input {
  padding: 8px;
  margin: 5px;
  border: 1px solid #ccc;
  border-radius: 4px;
}
</style>