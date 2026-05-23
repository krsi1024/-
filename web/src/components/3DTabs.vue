<script setup>
defineProps({
    modelValue: {
        type: [String, Number],
        required: true
    },
    options: {
        type: Array,
        default: () => [],
        required: true
    }
})

const emit = defineEmits(['update:modelValue', 'change'])

const handleSelect = (value) => {
    emit('update:modelValue', value)
    emit('change', value)
}
</script>

<template>
    <div class="btn-group">
        <button v-for="item in options" :key="item.value" type="button" class="btn"
            :class="{ 'is-active': modelValue === item.value }" @click="handleSelect(item.value)">
            {{ item.label }}
        </button>
    </div>
</template>

<style scoped>
.btn-group {
    display: flex;
    flex-wrap: nowrap;
    position: relative;
    top: -3px;
}

.btn {
    font: inherit;
    background-color: #f0f0f0;
    border: 0;
    color: #6b6b6b;
    font-size: 14px;
    padding: 0.375em 1em;
    text-shadow: 0 0.0625em 0 #fff;
    box-shadow: inset 0 0.0625em 0 0 #f4f4f4, 0 0.0625em 0 0 #efefef,
        0 0.125em 0 0 #ececec, 0 0.25em 0 0 #e0e0e0, 0 0.3125em 0 0 #dedede,
        0 0.375em 0 0 #dcdcdc, 0 0.425em 0 0 #cacaca, 0 0.425em 0.5em 0 #cecece;
    transition: 0.23s ease;
    cursor: pointer;
    font-weight: bold;
    margin: -1px;
    position: relative;

    border-radius: 0;
}

.btn:first-child {
    border-top-left-radius: 0.5em;
    border-bottom-left-radius: 0.5em;
}

.btn:last-child {
    border-top-right-radius: 0.5em;
    border-bottom-right-radius: 0.5em;
}

.btn:active {
    translate: 0 0.225em;
    box-shadow: inset 0 0.03em 0 0 #f4f4f4, 0 0.03em 0 0 #efefef,
        0 0.0625em 0 0 #ececec, 0 0.125em 0 0 #e0e0e0, 0 0.125em 0 0 #dedede,
        0 0.2em 0 0 #dcdcdc, 0 0.225em 0 0 #cacaca, 0 0.225em 0.375em 0 #cecece;
    letter-spacing: 0.1em;
    color: var(--vt-c-primary);
}

.btn.is-active {
    color: var(--vt-c-primary);
}

.btn:focus {
    color: var(--vt-c-primary);
    outline: none;
}
</style>